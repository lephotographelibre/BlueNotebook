#!/usr/bin/env bash
# Liste les tags d'une image publique Docker Hub (taille, date de publication, plateforme, digest)
# Usage : ./dockerhub_tags.sh [proprietaire/image]
set -euo pipefail

REPO="${1:-jmdigne/bluenotebook}"
REPO="${REPO,,}"                              # Docker Hub exige des minuscules
[[ "$REPO" == */* ]] || REPO="library/$REPO"  # images officielles (ex. : alpine)

for cmd in curl jq; do
  command -v "$cmd" >/dev/null || { echo "Commande manquante : $cmd" >&2; exit 1; }
done

FORMAT='%-12s %9s   %-19s  %-14s %s\n'
URL="https://hub.docker.com/v2/repositories/$REPO/tags?page_size=100"
LIGNES=""

# L'API est paginée (100 tags maximum par page) : on suit le lien "next"
while [ -n "$URL" ]; do
  page=$(curl -fsS "$URL") || { echo "Image introuvable ou privée, ou erreur réseau : $REPO" >&2; exit 1; }
  # Une ligne par plateforme réelle (hors attestations "unknown")
  LIGNES+=$(jq -r '.results[] | . as $t | .images[] | select(.os != "unknown")
    | [ $t.name,
        "\(.size / 1e6 | round) Mo",
        (($t.last_updated // "-")[0:19] | sub("T"; " ")),
        "\(.os)/\(.architecture)",
        ($t.digest // .digest // "-")[0:19] ] | @tsv' <<<"$page")$'\n'
  URL=$(jq -r '.next // empty' <<<"$page")
done

echo "docker.io/$REPO"
printf "$FORMAT" TAG TAILLE "PUBLICATION (UTC)" PLATEFORME DIGEST
while IFS=$'\t' read -r tag taille date plateforme digest; do
  [ -n "$tag" ] || continue
  printf "$FORMAT" "$tag" "$taille" "$date" "$plateforme" "$digest"
done < <(sort -t $'\t' -k1,1rV <<<"$LIGNES")
