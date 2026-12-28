#!/bin/bash
# Ajoute dev/scripts/release_asset_template.md à la fin de la description d'une release GitHub.
# Le texte déjà présent est conservé. Relancer le script remplace la partie ajoutée
# (repérée par deux commentaires HTML invisibles), sans créer de doublon.
#
# Usage: ./update_release_notes.sh <version> [--dry-run]
#   --dry-run : affiche la description obtenue sans rien modifier sur GitHub

set -e

VERSION=$1
if [ -z "$VERSION" ]; then
  echo "Usage: $0 <version> [--dry-run]"
  exit 1
fi

TEMPLATE="$(cd "$(dirname "$0")" && pwd)/release_asset_template.md"
API="${GITHUB_API_URL:-https://api.github.com}/repos/lephotographelibre/BlueNotebook/releases"
START="<!-- release_asset_template:start -->"
END="<!-- release_asset_template:end -->"

if ! command -v jq > /dev/null; then
  echo "❌ Commande 'jq' introuvable"
  exit 1
fi
if [ -z "$GITHUB_TOKEN" ]; then
  echo "❌ GITHUB_TOKEN non défini"
  exit 1
fi
if ! grep -qF "BlueNotebook-$VERSION-x86_64.AppImage" "$TEMPLATE"; then
  echo "❌ $TEMPLATE ne correspond pas à la version $VERSION (lancez update_version.sh)"
  exit 1
fi

# Description actuelle, lue au dernier moment
RELEASE=$(curl -sS --fail-with-body \
  -H "Authorization: token $GITHUB_TOKEN" \
  -H "Accept: application/vnd.github+json" \
  "$API/tags/v$VERSION") || { echo "❌ Release v$VERSION illisible : $RELEASE"; exit 1; }
RELEASE_ID=$(jq -r '.id' <<< "$RELEASE")

# Texte à ajouter. La section de l'installateur Windows, construit à part, n'est
# gardée que si son .exe est dans la release : relancer le script après l'avoir envoyé.
NOTES=$(tr -d '\r' < "$TEMPLATE")
if ! jq -e --arg exe "BlueNotebook-Setup-$VERSION.exe" 'any(.assets[]?; .name == $exe)' <<< "$RELEASE" > /dev/null; then
  echo "ℹ️  BlueNotebook-Setup-$VERSION.exe absent de la release : section Windows installer omise" >&2
  NOTES=$(awk '/^## /{skip = /^## A new Windows installer/} !skip' <<< "$NOTES")
fi

# Modèle déjà collé à la main (sans les repères) : ne pas l'ajouter une seconde fois
if jq -e --arg tpl "$NOTES" --arg start "$START" '
  (.body // "" | gsub("\r"; "") | split("\n")) as $lines
  | (.body // "" | contains($start) | not)
    and any($tpl | split("\n")[] | select(startswith("## ")); . as $t | $lines | index($t) != null)
  ' <<< "$RELEASE" > /dev/null; then
  echo "⚠️  Le modèle semble déjà présent (ajout manuel) : description non modifiée"
  exit 0
fi

PAYLOAD=$(jq --arg tpl "$NOTES" --arg start "$START" --arg end "$END" '
  (.body // "") as $b
  | ($start + "\n" + $tpl + "\n" + $end) as $block
  | ($b | index($start)) as $i
  | ($b | index($end)) as $j
  | if $i != null and $j != null and $j > $i
    then ($b | split($start)[0]) + $block + ($b | split($end)[1:] | join($end))
    elif $i != null or $j != null then error("repères incomplets dans la description")
    elif $b == "" then $block
    else $b + "\n\n" + $block end
  | {body: .}' <<< "$RELEASE")

if [ "$2" = "--dry-run" ]; then
  jq -r '.body' <<< "$PAYLOAD"
  exit 0
fi

RESPONSE=$(curl -sS --fail-with-body -X PATCH \
  -H "Authorization: token $GITHUB_TOKEN" \
  -H "Accept: application/vnd.github+json" \
  --data-binary @- "$API/$RELEASE_ID" <<< "$PAYLOAD") || { echo "❌ Échec de la mise à jour : $RESPONSE"; exit 1; }
echo "✅ Description de la release v$VERSION mise à jour : $(jq -r '.html_url' <<< "$RESPONSE")"
