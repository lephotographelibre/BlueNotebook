#!/usr/bin/env bash
# Liste les tags d'une image publique ghcr.io (taille, date de build, plateforme, digest)
# Usage : ./ghcr_tags.sh [proprietaire/image]
set -euo pipefail

REPO="${1:-lephotographelibre/bluenotebook}"
REPO="${REPO,,}"   # ghcr.io exige des minuscules
API="https://ghcr.io/v2/$REPO"
ACCEPT="application/vnd.oci.image.index.v1+json,application/vnd.docker.distribution.manifest.list.v2+json,application/vnd.oci.image.manifest.v1+json,application/vnd.docker.distribution.manifest.v2+json"

for cmd in curl jq; do
  command -v "$cmd" >/dev/null || { echo "Commande manquante : $cmd" >&2; exit 1; }
done

# Jeton anonyme : aucun compte nécessaire pour une image publique
TOKEN=$(curl -sS "https://ghcr.io/token?scope=repository:$REPO:pull" | jq -r '.token // empty')
[ -n "$TOKEN" ] || { echo "Image introuvable ou privée : $REPO" >&2; exit 1; }

get() { curl -fsSL -H "Authorization: Bearer $TOKEN" -H "Accept: $ACCEPT" "$API/$1"; }

TAGS=$(get "tags/list?n=1000" | jq -r '.tags[]?' | sort -rV)

FORMAT='%-12s %9s   %-19s  %-14s %s\n'
echo "ghcr.io/$REPO"
printf "$FORMAT" TAG TAILLE BUILD PLATEFORME DIGEST

for tag in $TAGS; do
  digest=$(curl -fsSI -H "Authorization: Bearer $TOKEN" -H "Accept: $ACCEPT" "$API/manifests/$tag" \
    | tr -d '\r' | awk 'tolower($1) == "docker-content-digest:" {print $2}')
  manifest=$(get "manifests/$tag")

  # Image multi-plateforme : on suit chaque plateforme réelle (hors attestations)
  if jq -e '.manifests' <<<"$manifest" >/dev/null; then
    refs=$(jq -r '.manifests[] | select(.platform.os != "unknown") | .digest' <<<"$manifest")
  else
    refs="$tag"
  fi

  for ref in $refs; do
    m=$(get "manifests/$ref")
    taille=$(jq -r '([.layers[].size] | add) / 1e6 | round' <<<"$m")
    config=$(get "blobs/$(jq -r '.config.digest' <<<"$m")")
    build=$(jq -r '(.created // "-")[0:19] | sub("T"; " ")' <<<"$config")
    plateforme=$(jq -r '"\(.os)/\(.architecture)"' <<<"$config")
    printf "$FORMAT" "$tag" "$taille Mo" "$build" "$plateforme" "${digest:0:19}"
  done
done
