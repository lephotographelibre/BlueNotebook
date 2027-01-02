
![BlueNotebook](docs/bluenotebook_bandeau.jpg)

[![License GNU](https://img.shields.io/github/license/lephotographelibre/BlueNotebook)](https://www.gnu.org/licenses/>)
![Static Badge](https://img.shields.io/badge/Python-3.11.13-green)
![Static Badge](https://img.shields.io/badge/PythonQt5-5.15.11-blue)
[![Docker Pulls](https://img.shields.io/docker/pulls/jmdigne/bluenotebook?style=flat-square&logo=docker)](https://img.shields.io/docker/pulls/jmdigne/bluenotebook)


[🇺🇸 🇬🇧 English](./README.md) | [🇫🇷 🇨🇦 Français](./README.fr.md) | [🇪🇸 Español](./README.es.md)

BlueNotebook est une application de journalisation et de prise de notes conçue pour les utilisateurs qui apprécient la puissance et la portabilité du Markdown, tout en bénéficiant d'une interface graphique riche et d'outils d'organisation avancés. Ce document analyse ses fonctionnalités en quatre couches superposées, de l'outil d'écriture de base à la plateforme de gestion de la connaissance.

![BlueNotebook](docs/Screencopy/V4.2.5_MainPageEn.jpg)

![Bluenotebook_the_writing_experience](docs/Bluenotebook_the_writing_experience.png)

### Niveau 1 : L'Éditeur - Le Cœur de l'Expérience d'Écriture

Ce niveau concerne l'environnement d'écriture immédiat : la capacité à saisir et formater du texte de manière efficace.

#### Fonctionnalités Actuelles

*   **Éditeur Markdown Complet** : Le cœur de l'application est un éditeur de texte avec une coloration syntaxique en temps réel pour tous les éléments Markdown (titres, listes, gras, italique, code, liens, etc.).
*   **Aperçu HTML Instantané** : Un panneau d'aperçu (`F5`) affiche le rendu final de votre document, se mettant à jour quasi instantanément pendant que vous tapez.
*   **Personnalisation Visuelle Poussée** : L'utilisateur peut personnaliser entièrement l'apparence de l'éditeur via les Préférences, incluant la police, la taille, et la couleur de chaque élément syntaxique (texte, fond, titres, listes, code, tags, etc.).
*   **Gestion de Thèmes** : Possibilité de sauvegarder et de charger des thèmes de couleurs complets pour l'éditeur, permettant de basculer rapidement entre des environnements de travail (ex: "Classic Light", "Classic Dark").
*   **Menus de Formatage Accessibles** : Un menu "Formater" complet et un menu contextuel (clic droit) permettent d'appliquer rapidement des styles sans mémoriser toute la syntaxe Markdown.
*   **Aides à l'Édition** :
    *   **Numérotation des lignes** : Optionnelle, pour se repérer dans les longs documents.
    *   **Zoom dynamique** : `Ctrl + Molette` pour ajuster la taille du texte à la volée.
    *   **Nettoyage de paragraphe** : Une fonction pour fusionner les lignes et supprimer les espaces superflus, très utile après un copier-coller.

### Niveau 2 : Le Journal - La Dimension Temporelle

Ce niveau se concentre sur la fonctionnalité principale de BlueNotebook : la tenue d'un journal chronologique.

#### Fonctionnalités Actuelles

*   **Une Note par Jour** : Le concept central est un fichier par jour, nommé `AAAAMMJJ.md`. Cela garantit la simplicité et la portabilité des données.
*   **Navigation Temporelle** : Le panneau de navigation (`F6`) contient un calendrier où les jours avec une note sont mis en évidence. Un clic ouvre la note correspondante. Des boutons "Précédent", "Suivant" et "Aujourd'hui" facilitent la navigation séquentielle.
*   **Gestion Intelligente de la Sauvegarde** : Lors de la sauvegarde (`Ctrl+S`), si la note du jour existe déjà, l'application propose d'ajouter le nouveau contenu à la suite, ce qui est idéal pour compléter ses pensées au fil de la journée.
*   **Sauvegarde et Restauration Complètes** : Des outils intégrés permettent de créer une archive `.zip` de l'intégralité du journal (notes, images, pièces jointes) et de la restaurer de manière sécurisée (le journal actuel est sauvegardé avant d'être remplacé).
*   **Export du Journal** : Possibilité d'exporter une sélection de notes (par plage de dates et/ou par tag) dans des formats professionnels comme le **PDF** (paginé, avec couverture) et l'**EPUB** (avec table des matières, couverture et images intégrées).

### Niveau 3 : La Prise de Notes - Enrichir le Contenu

Ce niveau couvre les outils qui permettent de créer des notes riches et structurées, au-delà du simple texte.

#### Fonctionnalités Actuelles

*   **Système de Modèles (Templates)** :
    *   Créer des notes à partir de modèles prédéfinis (`Fichier > Nouveau...`).
    *   Sauvegarder une note actuelle comme un nouveau modèle (`Fichier > Sauvegarder comme Modèle...`).
    *   Insérer le contenu d'un modèle à n'importe quel endroit dans une note existante.
    *   Utilisation de placeholders dynamiques comme `{{date}}` et `{{horodatage}}`.
*   **Gestion des Pièces Jointes** : Une fonction "Attachement" copie n'importe quel fichier (PDF, document, etc.) dans un dossier `attachments/` du journal et insère un lien Markdown, garantissant la portabilité.
*   **Intégrations Externes Riches** : Le menu "Intégrations" permet d'enrichir les notes avec du contenu dynamique :
    *   **Cartes** : Insertion de cartes statiques à partir de coordonnées GPS ou d'une trace GPX.
    *   **Contenu Multimédia** : Intégration de vidéos YouTube (avec récupération optionnelle de la transcription).
    *   **Données contextuelles** : Ajout de la météo du jour, des données astronomiques (lever/coucher du soleil, phase de lune) ou des informations sur un livre via son ISBN.
    *   **Données EXIF** : Extraction et affichage des métadonnées d'une photo (lieu, date, appareil).
*   **Conversion PDF vers Markdown** : Outil intégré pour convertir un document PDF en texte Markdown éditable.

### Niveau 4 : La Gestion de la Connaissance - Connecter les Idées

Ce niveau représente la capacité de l'application à aider l'utilisateur à organiser, retrouver et créer des liens entre ses informations.

#### Fonctionnalités Actuelles

*   **Système de Tags** : Utilisation d'une syntaxe simple (`@@tag`) pour catégoriser l'information. Les tags sont normalisés (insensibles à la casse et aux accents) pour une meilleure cohérence.
*   **Indexation Asynchrone** : Au démarrage, un processus en arrière-plan scanne tout le journal pour créer un index des tags, ce qui permet des recherches quasi-instantanées sans bloquer l'interface.
*   **Recherche par Tag** : Le panneau de navigation permet de rechercher un tag spécifique. Les résultats affichent la date et le contexte de chaque occurrence.
*   **Navigation par Clic** : Un clic sur un résultat de recherche ouvre la note correspondante et positionne le curseur **directement à la ligne où le tag a été trouvé**.
*   **Découverte Visuelle** :
    *   **Nuage de Tags** : Affiche les tags les plus utilisés, offrant une vue d'ensemble des thèmes principaux du journal. Un clic sur un tag lance une recherche.
    *   **Plan du document** (`F7`) : Affiche une vue hiérarchique des titres du document actuel, permettant de naviguer rapidement dans les notes longues et structurées.
*   **Lecteur de Documents Intégré** : Le panneau lecteur (`F8`) permet d'afficher des documents EPUB et PDF à côté de l'éditeur, facilitant la prise de notes à partir de sources externes.

#### Gestion des Tâches : le Cycle de Vie d'un TODO

Une tâche est une simple ligne de la note contenant le tag `@@TODO`. Elle reste donc lisible et modifiable dans n'importe quel éditeur de texte.

| Étape | Dans BlueNotebook | Ligne dans la note |
|---|---|---|
| **Créer** | Trois façons, décrites ci-dessous | `- [ ] @@TODO Acheter du pain` |
| **Suivre** | Panneau TODO (`F4`) : toutes les tâches du journal. Un double-clic ouvre la note à la bonne ligne | *inchangée* |
| **Terminer** | Clic droit sur la tâche > « ✅ Terminé » | `- [x] @@DONE Acheter du pain` |
| **Retrouver** | Recherche du tag `@@DONE` dans le panneau de navigation | *inchangée* |

**Trois façons de créer une tâche :**

*   **Depuis un texte existant** : dans une note du journal, sélectionnez un ou plusieurs mots, puis clic droit > « Transformer en tâche TODO » (`Ctrl+Shift+T`). La tâche est ajoutée à la section TODO de la note ouverte, et le texte d'origine reste en place. Chaque ligne sélectionnée devient une tâche.
*   **Depuis le panneau TODO** : clic droit > « Ajouter une tâche @@TODO ». La tâche est ajoutée à la note d'aujourd'hui, créée si besoin, même si vous lisez une autre note.
*   **Au clavier** : écrivez `@@TODO` dans une note du journal et enregistrez-la, puis cliquez sur le titre du panneau TODO pour actualiser la liste.

L'application enregistre la note et met à jour les listes après chaque ajout ou tâche terminée avec les menus. Si la note ouverte contient des modifications non enregistrées, une confirmation est d'abord demandée.

---

**Documentation de BlueNotebook**

[🇺🇸 🇬🇧 BlueNotebook Functional Documentation](./docs/functional_documentation_en.md)

[🇺🇸 🇬🇧 BlueNotebook Technical Documentation](./docs/technical_documentation.md)

[🇺🇸 🇬🇧 BlueNotebook Online Help](./bluenotebook/resources/html/online_help.md)

[🇫🇷 🇨🇦 BlueNotebook Documentation Fonctionnelle](./docs/documentation_fonctionnelle.md)

[🇫🇷 🇨🇦 BlueNotebook Documentation Technique](./docs/documentation_technique.md)

[🇫🇷 🇨🇦 BlueNotebook Aide en ligne - French](./bluenotebook/resources/html/aide_en_ligne.md)

[🇪🇸 BlueNotebook Documentación Funcional](./docs/documentacion_funcional_es.md)

[🇪🇸 BlueNotebook Ayuda en línea - Spanish](./bluenotebook/resources/html/ayuda_en_linea.md)

## Installer et lancer BlueNotebook

Plusieurs paquets sont disponibles pour Linux : AppImage, Flatpak local et image Docker (Docker Hub et GitHub Packages).

Un installateur Windows est également disponible.

La liste complète se trouve sur la page des versions : <https://github.com/lephotographelibre/BlueNotebook/releases>.

## **Captures d'écran**

L'éditeur Markdown et le plan du document ![BlueNotebook](docs/Screencopy/V4.2.6_Editor_english.jpg)

Le journal et le gestionnaire de tâches sous Linux ![BlueNotebook](docs/Screencopy/V4.2.6_Journal_english.jpg)

Le lecteur EPUB/PDF intégré ![BlueNotebook](docs/Screencopy/V4.2.6_Reader_english.jpg)

La gestion des notes ![BlueNotebook](docs/Screencopy/V4.2.6_Note-taking_english.jpg)

L'éditeur Markdown sous Windows ![BlueNotebook](docs/Screencopy/V4.1.0_Windows_Editor_English.jpg)

La gestion des notes sous Windows ![BlueNotebook](docs/Screencopy/V4.1.0_Windows_Notes_English.jpg)

## **Licence**

BlueNotebook est un logiciel libre, distribué sous licence GNU GPL version 3 ou ultérieure. Seul le texte anglais ci-dessous fait foi.

This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with this program.  If not, see <https://www.gnu.org/licenses/>.

Copyright (C) 2025-2027 Jean-Marc DIGNE
