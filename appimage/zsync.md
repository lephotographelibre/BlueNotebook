# Support des mises à jour delta avec zsync

## Introduction

Le format `.zsync` permet aux utilisateurs de mettre à jour leur AppImage en ne téléchargeant que les blocs modifiés entre deux versions, réduisant considérablement la bande passante nécessaire (généralement 80-95% d'économie).

## Mise en œuvre

### 1. Script de build AppImage (`appimage/build_all_appimage.sh`)

#### Variables
```bash
ZSYNC_NAME="${APPIMAGE_NAME}.zsync"
APPIMAGE_URL="https://github.com/lephotographelibre/BlueNotebook/releases/download/${GIT_TAG}/${APPIMAGE_NAME}"
UPDATE_INFO="gh-releases-zsync|lephotographelibre|BlueNotebook|latest|BlueNotebook-*-x86_64.AppImage.zsync"
```

#### Installation de zsync dans l'image Docker
Le paquet `zsync`, qui fournit `zsyncmake`, est installé dans l'image Docker runtime :
```dockerfile
RUN apt-get update && apt-get install -y \
    zsync \
    ...
```

#### Informations de mise à jour intégrées à l'AppImage
L'option `-u` d'`appimagetool` inscrit `UPDATE_INFO` dans l'AppImage. AppImageUpdate y lit où trouver le `.zsync` de la dernière release GitHub :
```bash
ARCH=x86_64 "$APPIMAGETOOL" -u "$UPDATE_INFO" "$APPDIR" "$APPIMAGE_NAME"
```

Avec cette option, `appimagetool` crée aussi son propre `.zsync` dans `build_<version>/`. Il ne faut pas le publier : il est calculé avant l'ajout de l'icône à la fin de l'AppImage, donc invalide. `cleanup.sh` le supprime.

#### Génération du fichier .zsync
Le `.zsync` publié est créé une fois l'AppImage définitive. Toute modification ultérieure de l'AppImage le rendrait invalide.
```bash
docker run --rm \
    --user "$(id -u):$(id -g)" \
    --security-opt label=disable \
    -v "$SCRIPT_DIR:/output" \
    -w /output \
    "$DOCKER_IMAGE" \
    zsyncmake -u "$APPIMAGE_URL" -o "$ZSYNC_NAME" "$APPIMAGE_NAME"
```

Si la génération échoue, le build s'arrête.

### 2. Script de packaging (`dev/scripts/build_assets.sh`)

Le fichier `.zsync` est déplacé vers le répertoire `assets/` :
```bash
mv -v BlueNotebook-$VERSION-x86_64.AppImage.zsync ../assets/BlueNotebook-$VERSION-x86_64.AppImage.zsync
```

### 3. Script d'upload (`dev/scripts/upload_asset.sh`)

Type MIME des fichiers `.zsync` :
```bash
*.zsync)
  CONTENT_TYPE="application/x-zsync"
  ;;
```

## Fichiers générés pour une release

Pour chaque version, les fichiers suivants sont générés et uploadés :

| Fichier | Description |
|---------|-------------|
| `BlueNotebook-X.Y.Z-x86_64.AppImage` | AppImage exécutable |
| `BlueNotebook-X.Y.Z-x86_64.AppImage.zsync` | Fichier de métadonnées pour mises à jour delta |

Chaque release marquée « latest » sur GitHub doit contenir le `.zsync`, sinon AppImageUpdate ne trouve pas la mise à jour. Les pré-releases et les brouillons sont ignorés.

## Utilisation côté utilisateur

Mise à jour avec [AppImageUpdate](https://github.com/AppImageCommunity/AppImageUpdate) :
```bash
AppImageUpdate BlueNotebook-<version>-x86_64.AppImage
```

Les AppImages jusqu'à la version 5.1.0 ne contiennent pas les informations de mise à jour : il faut télécharger la version suivante à la main.

Pour vérifier qu'une AppImage les contient :
```bash
./BlueNotebook-<version>-x86_64.AppImage --appimage-updateinformation
```

L'outil `zsync` classique (0.6.2) ne convient pas : il ne gère pas `https`, que GitHub impose.

## Fonctionnement technique

1. Le fichier `.zsync` contient des checksums par blocs de l'AppImage
2. AppImageUpdate compare les blocs locaux avec les checksums distants
3. Seuls les blocs différents sont téléchargés
4. Les blocs sont fusionnés pour reconstruire la nouvelle version

## Avantages

- **Bande passante réduite** : Téléchargement de ~5-20% au lieu de 100%
- **Mises à jour plus rapides** : Moins de données à transférer
- **Économie serveur** : Moins de charge sur GitHub
- **Fiabilité** : Reprise possible en cas d'interruption
