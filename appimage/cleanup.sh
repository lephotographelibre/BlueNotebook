#!/bin/bash
# Script de nettoyage des fichiers de build

set -e

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo -e "${YELLOW}Nettoyage des fichiers de build BlueNotebook 5.0.2...${NC}"
echo ""

# Supprimer le répertoire de build
if [ -d "/home/jm/github/BlueNotebook/appimage/build_5.0.2" ]; then
    echo -e "${YELLOW}Suppression du répertoire de build...${NC}"
    rm -rf "/home/jm/github/BlueNotebook/appimage/build_5.0.2"
    echo -e "${GREEN}✓ Répertoire de build supprimé${NC}"
fi

# Supprimer l'image Docker
if docker image inspect "bluenotebook-appimage:5.0.2" &> /dev/null; then
    echo -e "${YELLOW}Suppression de l'image Docker...${NC}"
    docker rmi "bluenotebook-appimage:5.0.2"
    echo -e "${GREEN}✓ Image Docker supprimée${NC}"
else
    echo -e "${YELLOW}⚠ Image Docker déjà supprimée${NC}"
fi

echo ""
echo -e "${GREEN}═══════════════════════════════════════════════════${NC}"
echo -e "${GREEN}  Nettoyage terminé${NC}"
echo -e "${GREEN}═══════════════════════════════════════════════════${NC}"
echo ""
echo -e "${YELLOW}Fichiers conservés:${NC}"
echo "  • BlueNotebook-5.0.2-x86_64.AppImage"
echo "  • BlueNotebook-5.0.2.desktop"
echo "  • bluenotebook_256-x256_fond_blanc.png"
echo "  • install_BlueNotebook-5.0.2.sh"
echo "  • uninstall_BlueNotebook-5.0.2.sh"
echo "  • cleanup.sh (ce script)"
echo ""
