#!/bin/bash
# Packaging script to build assets for a release, with the version passed as a parameter.
# The assets will be available in the format: BlueNotebook-VERSION-xxx.yyy
#
# to be run into the scrpts folder of the repo, with the version as parameter. !!

if [ -z "$1" ]; then
  echo "Usage: $0 <version>"
  exit 1
fi

VERSION=$1

# --- Journalisation : affichage à l'écran ET dans assets/YYYY_MM_DD_HH_MM_build_assets.log ---
# Le script se relance lui-même sous "script" (util-linux) plutôt que via "| tee" :
# sans vrai terminal, flatpak répond "non" d'office à ses questions et docker
# n'affiche plus sa progression.
if [ -z "$BUILD_ASSETS_LOG" ]; then
    if ! command -v script > /dev/null; then
        echo "❌ Commande 'script' introuvable (paquet util-linux-script sous Fedora)"
        exit 1
    fi
    # assets/ ne contient que des fichiers générés : il peut être vidé ou supprimé
    mkdir -p "$(dirname "$0")/../../assets"
    LOG_FILE="$(cd "$(dirname "$0")/../.." && pwd)/assets/$(date +%Y_%m_%d_%H_%M)_build_assets.log"
    echo "📝 Log : $LOG_FILE"
    BUILD_ASSETS_LOG="$LOG_FILE" script --quiet --flush --return \
        --command "$(printf '%q ' bash "$0" "$@")" "$LOG_FILE"
    status=$?
    echo "📝 Log : $LOG_FILE"
    exit $status
fi
unset BUILD_ASSETS_LOG

# cd Bluenotebook
cd ../..

# --- Contrôle des versions avant tout build ---
# Le build Flatpak utilise le manifeste local, mais télécharge le code depuis le
# tag GitHub : main.py et le metainfo sont donc vérifiés dans le tag lui-même.
check_versions() {
    local tag="v$VERSION"
    local repo_url="https://github.com/lephotographelibre/BlueNotebook.git"
    local app_id="io.github.lephotographelibre.BlueNotebook"
    local errors=0
    local found status

    echo "--- Checking versions ($VERSION) ---"

    # 1. Manifeste Flatpak (copie locale)
    found=$(sed -nE 's/^[[:space:]]*tag:[[:space:]]*([^[:space:]#]+).*/\1/p' "flatpak/$app_id.yaml")
    if [ "$found" = "$tag" ]; then
        echo "✅ Manifeste Flatpak : $found"
    else
        echo "❌ Manifeste Flatpak : tag '$found' au lieu de '$tag' (flatpak/$app_id.yaml)"
        errors=1
    fi

    # 2. Existence du tag sur GitHub (code retour 2 = tag absent)
    git ls-remote --exit-code --tags "$repo_url" "refs/tags/$tag" > /dev/null
    status=$?
    if [ $status -eq 2 ]; then
        echo "❌ Le tag $tag n'existe pas sur GitHub"
        return 1
    elif [ $status -ne 0 ] || ! git fetch --quiet --no-tags "$repo_url" "refs/tags/$tag"; then
        echo "❌ Impossible de lire le tag $tag sur GitHub (réseau ?)"
        return 1
    fi
    echo "✅ Tag GitHub : $tag"

    # 3. main.py dans le tag
    found=$(git show FETCH_HEAD:bluenotebook/main.py | sed -nE 's/^[[:space:]]*version = "([^"]+)".*/\1/p' | head -n 1)
    if [ "$found" = "$VERSION" ]; then
        echo "✅ main.py ($tag) : $found"
    else
        echo "❌ main.py ($tag) : version '$found' au lieu de '$VERSION'"
        errors=1
    fi

    # 4. Metainfo dans le tag : dernière release déclarée
    found=$(git show "FETCH_HEAD:flatpak/$app_id.metainfo.xml" | sed -nE 's/.*<release [^>]*version="([^"]+)".*/\1/p' | head -n 1)
    if [ "$found" = "$VERSION" ]; then
        echo "✅ Metainfo ($tag) : $found"
    else
        echo "❌ Metainfo ($tag) : release '$found' au lieu de '$VERSION'"
        errors=1
    fi

    return $errors
}

if ! check_versions; then
    echo ""
    echo "❌ Versions incohérentes : build annulé, rien n'a été construit ni publié."
    echo "   Lancez dev/scripts/update_version.sh <ancienne> <nouvelle>, committez,"
    echo "   puis créez et poussez le tag avant de relancer ce script."
    exit 1
fi
echo ""

source ~/.bash_profile
source ~/.bashrc
pyenv activate .venv_3.11.13
pip install requirements-parser PyYAML


echo "--- Starting Docker Image Build ---"
## Build Docker
#docker build -f docker/Dockerfile -t "bluenotebook:$VERSION" -t bluenotebook:latest .
# Récupère le hash du dernier commit de la branche main
LATEST_COMMIT=$(git ls-remote https://github.com/lephotographelibre/BlueNotebook.git HEAD | cut -f1)
# Lance le build avec le hash du commit
docker build --build-arg GIT_COMMIT=$LATEST_COMMIT -f docker/Dockerfile  -t "bluenotebook:$VERSION" -t bluenotebook:latest .

# dockerhub
echo "--- Docker tag ---"
# 2. Tag for Docker Hub with the specific version
docker tag "bluenotebook:$VERSION" "jmdigne/bluenotebook:$VERSION"
# 3. Tag for Docker Hub with the latest tag
docker tag "bluenotebook:$VERSION" jmdigne/bluenotebook:latest

echo "--- Docker tag push to dockerhub ---"
# 4. Push both tags
#
# dont forget to log to dockerhub first with: docker login !!
#
docker push "jmdigne/bluenotebook:$VERSION"
docker push jmdigne/bluenotebook:latest


echo "--- Docker tag push to github package ---"
if [ -z "$GITHUB_TOKEN" ]; then
    echo "⚠️  GITHUB_TOKEN non défini"
    exit 1
fi
echo $GITHUB_TOKEN | docker login ghcr.io -u lephotographelibre --password-stdin
docker tag "bluenotebook:$VERSION" "ghcr.io/lephotographelibre/bluenotebook:$VERSION"
docker push "ghcr.io/lephotographelibre/bluenotebook:$VERSION"


echo "--- Docker list images ---"
#5. List images
docker images

# Create a tar.gz archive of the Docker image
echo "Creating Docker image tar.gz archive as asset..."
docker save "bluenotebook:$VERSION" | gzip > "assets/BlueNotebook-$VERSION-docker.tar.gz"
ls -al assets
echo "...done"
echo "--- Docker Image Build Complete ---"

echo "--- Starting Flatpak Build ---"
## Build flatpak
cd flatpak
echo "--- Flatpak Clean previous installation ---"

# 0. Clean previous installation & install builder
flatpak list --user | grep BlueNotebook
flatpak uninstall --user io.github.lephotographelibre.BlueNotebook
flatpak list --user | grep BlueNotebook

#0. Install the builder
flatpak install flathub org.flatpak.Builder

echo "--- Flatpak python3-requirements ---"
# 1. Generate python3-requirements.yaml
python3 flatpak-pip-generator.py \
    --runtime=org.kde.Sdk//5.15-25.08 \
    --yaml \
    --output=./python3-requirements \
    --ignore-installed=markdown,Pygments \
    validators \
    meson-python \
    pycairo \
    hatchling \
    pybind11 \
    "cffi<2.0.0" \
    requests \
    markdown \
    beautifulsoup4 \
    WeasyPrint \
    gpxpy \
    py-staticmaps \
    geopy \
    EbookLib \
    Pillow \
    cairosvg \
    Pygments \
    pymdown-extensions \
    PyMuPDF \
    youtube-transcript-api \
    markitdown \
    readability-lxml \
    markdownify \
    pymupdf4llm
 
 

echo "--- Flatpak Build ---"
# 2. Build flatpak
# add  --install-deps-from=flathub 
flatpak run org.flatpak.Builder --user --install --force-clean --repo=repo build-dir ./io.github.lephotographelibre.BlueNotebook.yaml

echo "--- Flatpak List app ---"
# 3. List App
flatpak list --user | grep BlueNotebook
# 4. Create the distributable bundle (.flatpak) file
flatpak build-bundle repo "../assets/BlueNotebook-$VERSION.flatpak" io.github.lephotographelibre.BlueNotebook

echo "--- Flatpak Linter  ---"
# 5. run the linter (manifest/repo)
flatpak run --command=flatpak-builder-lint org.flatpak.Builder manifest io.github.lephotographelibre.BlueNotebook.yaml
flatpak run --command=flatpak-builder-lint org.flatpak.Builder repo repo
echo "--- Flatpak Build Complete ---"


cd ..
cd appimage
echo "--- Starting AppImage Build ---"
if ! ./build_all_appimage.sh $VERSION; then
    echo "❌ AppImage build failed! Build aborted."
    exit 1
fi
ls -al

echo "--- Starting AppImage Validation ---"
./validate_appimage.sh $VERSION
if [ $? -ne 0 ]; then
    echo "❌ AppImage validation failed! Build aborted."
    exit 1
fi
echo "--- AppImage Validation Complete ---"
echo ""

mv -v BlueNotebook-$VERSION-x86_64.AppImage ../assets/BlueNotebook-$VERSION-x86_64.AppImage
mv -v BlueNotebook-$VERSION-x86_64.AppImage.zsync ../assets/BlueNotebook-$VERSION-x86_64.AppImage.zsync
mv -v *.desktop ../assets/
# Copie temporaire créée par build_all_appimage.sh (original dans dev/scripts)
mv -v bluenotebook_256-x256_fond_blanc.png ../assets/
mv -v install_BlueNotebook-$VERSION.sh ../assets/install_BlueNotebook-$VERSION-AppImage.sh
mv -v uninstall_BlueNotebook-$VERSION.sh ../assets/uninstall_BlueNotebook-$VERSION-AppImage.sh
./cleanup.sh
rm ./cleanup.sh


echo "--- AppImage Build Complete ---"


echo "--- All asset builds finished ---"

echo "--- Assets List ---"
cd ..
# Modèle de page de release (original dans dev/scripts, non envoyé sur GitHub)
cp -v dev/scripts/release_asset_template.md assets/
ls -al assets

echo ""
echo "--- Starting Upload to GitHub Release ---"
if ! ./dev/scripts/upload_asset.sh $VERSION; then
    echo "❌ Upload failed! Release description not updated."
    exit 1
fi
echo "--- Upload Complete ---"

echo ""
echo "--- Updating GitHub Release description ---"
if ! ./dev/scripts/update_release_notes.sh $VERSION; then
    echo "❌ Release description not updated. Retry with: ./update_release_notes.sh $VERSION"
    exit 1
fi