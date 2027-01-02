
![BlueNotebook](docs/bluenotebook_bandeau.jpg)

[![License GNU](https://img.shields.io/github/license/lephotographelibre/BlueNotebook)](https://www.gnu.org/licenses/>)
![Static Badge](https://img.shields.io/badge/Python-3.11.13-green)
![Static Badge](https://img.shields.io/badge/PythonQt5-5.15.11-blue)
[![Docker Pulls](https://img.shields.io/docker/pulls/jmdigne/bluenotebook?style=flat-square&logo=docker)](https://img.shields.io/docker/pulls/jmdigne/bluenotebook)


[🇺🇸 🇬🇧 English](./README.md) | [🇫🇷 🇨🇦 Français](./README.fr.md) | [🇪🇸 Español](./README.es.md)

BlueNotebook is a journaling and note-taking desktop application designed for users who appreciate the power and portability of Markdown, while benefiting from a rich graphical interface and advanced organizational tools. This document analyzes its features in four overlapping layers, from the basic writing tool to the knowledge management platform.

![BlueNotebook](docs/Screencopy/V4.2.5_MainPageEn.jpg)

![Bluenotebook_the_writing_experience](docs/Bluenotebook_the_writing_experience.png)




### Level 1: The Editor - The Heart of the Writing Experience

This level concerns the immediate writing environment: the ability to enter and format text efficiently.

#### Current Features

*   **Complete Markdown Editor**: The core of the application is a text editor with real-time syntax highlighting for all Markdown elements (headings, lists, bold, italics, code, links, etc.).
*   **Instant HTML Preview**: A preview panel (`F5`) displays the final rendering of your document, updating almost instantly as you type.
*   **Advanced Visual Customization**: The user can fully customize the editor's appearance through the Preferences, including the font, size, and color of each syntax element (text, background, headings, lists, code, tags, etc.).
*   **Theme Management**: Ability to save and load complete color themes for the editor, allowing for quick switching between work environments (e.g., "Classic Light", "Classic Dark").
*   **Accessible Formatting Menus**: A comprehensive "Format" menu and a context menu (right-click) allow for quick style application without memorizing all the Markdown syntax.
*   **Editing Aids**:
    *   **Line Numbering**: Optional, to help navigate long documents.
    *   **Dynamic Zoom**: `Ctrl + Mouse Wheel` to adjust the text size on the fly.
    *   **Paragraph Cleanup**: A function to merge lines and remove superfluous spaces, very useful after a copy-paste.

 

### Level 2: The Journal - The Temporal Dimension

This level focuses on BlueNotebook's main feature: keeping a chronological journal.

#### Current Features

*   **One Note Per Day**: The central concept is one file per day, named `YYYYMMDD.md`. This ensures data simplicity and portability.
*   **Temporal Navigation**: The navigation panel (`F6`) contains a calendar where days with a note are highlighted. A click opens the corresponding note. "Previous," "Next," and "Today" buttons facilitate sequential navigation.
*   **Smart Save Management**: When saving (`Ctrl+S`), if the day's note already exists, the application offers to append the new content, which is ideal for adding thoughts throughout the day.
*   **Complete Backup and Restore**: Integrated tools allow creating a `.zip` archive of the entire journal (notes, images, attachments) and restoring it securely (the current journal is backed up before being replaced).
*   **Journal Export**: Ability to export a selection of notes (by date range and/or tag) into professional formats like **PDF** (paginated, with a cover) and **EPUB** (with a table of contents, cover, and embedded images).

 

### Level 3: Note-Taking - Enriching the Content

This level covers the tools that allow for the creation of rich and structured notes, beyond simple text.

#### Current Features

*   **Template System**:
    *   Create notes from predefined templates (`File > New...`).
    *   Save a current note as a new template (`File > Save as Template...`).
    *   Insert the content of a template anywhere in an existing note.
    *   Use of dynamic placeholders like `{{date}}` and `{{horodatage}}`.
*   **Attachment Management**: An "Attachment" function copies any file (PDF, document, etc.) into an `attachments/` folder in the journal and inserts a Markdown link, ensuring portability.
*   **Rich External Integrations**: The "Integrations" menu allows enriching notes with dynamic content:
    *   **Maps**: Insertion of static maps from GPS coordinates or a GPX trace.
    *   **Multimedia Content**: Integration of YouTube videos (with optional transcript retrieval).
    *   **Contextual Data**: Addition of the day's weather, astronomical data (sunrise/sunset, moon phase), or book information via its ISBN.
    *   **EXIF Data**: Extraction and display of a photo's metadata (location, date, camera).
*   **PDF to Markdown Conversion**: Integrated tool to convert a PDF document into editable Markdown text.

 

### Level 4: Knowledge Management - Connecting Ideas

This level represents the application's ability to help the user organize, retrieve, and create links between their information.

#### Current Features

*   **Tag System**: Use of a simple syntax (`@@tag`) to categorize information. Tags are normalized (case-insensitive and accent-insensitive) for better consistency.
*   **Asynchronous Indexing**: On startup, a background process scans the entire journal to create a tag index, allowing for near-instant searches without blocking the interface.
*   **Search by Tag**: The navigation panel allows searching for a specific tag. The results display the date and context of each occurrence.
*   **Click-to-Navigate**: Clicking on a search result opens the corresponding note and positions the cursor **directly at the line where the tag was found**.
*   **Visual Discovery**:
    *   **Tag Cloud**: Displays the most used tags, offering an overview of the journal's main themes. Clicking a tag starts a search.
    *   **Document Outline** (`F7`): Displays a hierarchical view of the current document's headings, allowing for quick navigation in long and structured notes.
*   **Integrated Document Reader**: The reader panel (`F8`) allows displaying EPUB and PDF documents alongside the editor, facilitating note-taking from external sources.

#### Task Management: the TODO Life Cycle

A task is simply a line of a note containing the `@@TODO` tag, so it can be read and edited in any text editor.

| Step | In BlueNotebook | Line in the note |
|---|---|---|
| **Create** | Three ways, described below | `- [ ] @@TODO Buy some bread` |
| **Track** | TODO panel (`F4`): every task in the journal. Double-click to open the note at the right line | *unchanged* |
| **Complete** | Right-click the task > "✅ Done" | `- [x] @@DONE Buy some bread` |
| **Find again** | Search for the `@@DONE` tag in the navigation panel | *unchanged* |

**Three ways to create a task:**

*   **From existing text**: in a journal note, select one or more words, then right-click > "Turn into TODO Task" (`Ctrl+Shift+T`). The task is added to the TODO section of the open note, and the original text stays in place. Each selected line becomes a task.
*   **From the TODO panel**: right-click > "Add a @@TODO task". The task is added to today's note, created if needed, even while you are reading another note.
*   **By typing**: write `@@TODO` in a journal note and save it, then click the title of the TODO panel to refresh the list.

The application saves the note and updates the lists each time you add or complete a task from the menus. If the open note contains unsaved changes, you are asked to confirm first.

 ---

 **BlueNotebook Documentation**

[🇺🇸 🇬🇧 BlueNotebook Functional Documentation](./docs/functional_documentation_en.md)

[🇺🇸 🇬🇧 BlueNotebook Technical Documentation](./docs/technical_documentation.md)

[🇺🇸 🇬🇧 BlueNotebook Online Help](./bluenotebook/resources/html/online_help.md)

[🇫🇷 🇨🇦 BlueNotebook Documentation Fonctionnelle](./docs/documentation_fonctionnelle.md)

[🇫🇷 🇨🇦 BlueNotebook Documentation Technique](./docs/documentation_technique.md)

[🇫🇷 🇨🇦 BlueNotebook Aide en ligne - French](./bluenotebook/resources/html/aide_en_ligne.md)

[🇪🇸 BlueNotebook Documentación Funcional](./docs/documentacion_funcional_es.md)

[🇪🇸 BlueNotebook Ayuda en línea - Spanish](./bluenotebook/resources/html/ayuda_en_linea.md)

 

## How to Run Bluenotebook 


To run BlueNotebook on your system, several packages are available for Linux: AppImage, Flatpak Local, and Docker Image (Docker Hub and GitHub packages). 

A Windows installer is now available.

See the list on the Release page <https://github.com/lephotographelibre/BlueNotebook/releases>.


## **Screenshots**


The Markdown Editor and outline panel ![BlueNotebook](docs/Screencopy/V4.2.6_Editor_english.jpg)

The Journal and the Task Manager on Linux ![BlueNotebook](docs/Screencopy/V4.2.6_Journal_english.jpg)

The Integrated EPUB/PDF Reader ![BlueNotebook](docs/Screencopy/V4.2.6_Reader_english.jpg)

Note-taking management ![BlueNotebook](docs/Screencopy/V4.2.6_Note-taking_english.jpg)

The Markdown Editor on Windows ![BlueNotebook](docs/Screencopy/V4.1.0_Windows_Editor_English.jpg)

Note-taking management on Windows ![BlueNotebook](docs/Screencopy/V4.1.0_Windows_Notes_English.jpg)



## **License**

This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with this program.  If not, see <https://www.gnu.org/licenses/>.

Copyright (C) 2025-2027 Jean-Marc DIGNE
