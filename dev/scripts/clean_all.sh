#!/bin/bash
# Nettoyage des fichiers générés par les builds (pour l'instant : Flatpak).
# Peut être lancé depuis n'importe quel dossier.
#
# Par défaut, supprime :
#   flatpak/build-dir         résultat du dernier build, recréé à chaque build
#   flatpak/.flatpak-builder  cache de compilation et téléchargements
# Avec --repo, supprime aussi :
#   flatpak/repo              dépôt local, source de l'application installée

usage() {
    cat << EOF
Usage: $(basename "$0") [options]
  -n, --dry-run  affiche ce qui serait supprimé, sans rien supprimer
  -y, --yes      ne demande pas de confirmation
      --repo     supprime aussi flatpak/repo
  -h, --help     affiche cette aide
EOF
}

DRY_RUN=0
ASSUME_YES=0
TARGETS=("flatpak/build-dir" "flatpak/.flatpak-builder")

while [ $# -gt 0 ]; do
    case "$1" in
        -n|--dry-run) DRY_RUN=1 ;;
        -y|--yes) ASSUME_YES=1 ;;
        --repo) TARGETS+=("flatpak/repo") ;;
        -h|--help) usage; exit 0 ;;
        *) echo "❌ Option inconnue : $1"; usage; exit 1 ;;
    esac
    shift
done

# Racine du projet, déduite de l'emplacement du script
cd "$(dirname "${BASH_SOURCE[0]}")/../.." || exit 1
if [ ! -f "flatpak/io.github.lephotographelibre.BlueNotebook.yaml" ]; then
    echo "❌ Racine du projet BlueNotebook introuvable ($PWD)"
    exit 1
fi

if pgrep -x flatpak-builder > /dev/null; then
    echo "❌ Un build Flatpak est en cours, nettoyage annulé"
    exit 1
fi

FOUND=()
for target in "${TARGETS[@]}"; do
    [ -d "$target" ] || continue
    # Sécurité : ne jamais supprimer un dossier contenant des fichiers suivis par git
    if ! tracked=$(git ls-files -- "$target"); then
        echo "❌ Vérification git impossible, nettoyage annulé"
        exit 1
    fi
    if [ -n "$tracked" ]; then
        echo "⚠️  $target contient des fichiers suivis par git : ignoré"
        continue
    fi
    FOUND+=("$target")
done

if [ ${#FOUND[@]} -eq 0 ]; then
    echo "✅ Rien à nettoyer"
    exit 0
fi

echo "--- Dossiers à supprimer dans $PWD ---"
du -shc -- "${FOUND[@]}"

if [ $DRY_RUN -eq 1 ]; then
    echo "Simulation : rien n'a été supprimé"
    exit 0
fi

if [ $ASSUME_YES -eq 0 ]; then
    read -r -p "Supprimer ces dossiers ? [o/N] " answer
    case "$answer" in
        o|O|oui|Oui|OUI) ;;
        *) echo "Nettoyage annulé"; exit 0 ;;
    esac
fi

errors=0
for target in "${FOUND[@]}"; do
    if rm -rf -- "$target"; then
        echo "✅ Supprimé : $target"
    else
        echo "❌ Suppression incomplète : $target"
        errors=1
    fi
done

exit $errors
