
![BlueNotebook](docs/bluenotebook_bandeau.jpg)

[![License GNU](https://img.shields.io/github/license/lephotographelibre/BlueNotebook)](https://www.gnu.org/licenses/>)
![Static Badge](https://img.shields.io/badge/Python-3.11.13-green)
![Static Badge](https://img.shields.io/badge/PythonQt5-5.15.11-blue)
[![Docker Pulls](https://img.shields.io/docker/pulls/jmdigne/bluenotebook?style=flat-square&logo=docker)](https://img.shields.io/docker/pulls/jmdigne/bluenotebook)


[🇺🇸 🇬🇧 English](./README.md) | [🇫🇷 🇨🇦 Français](./README.fr.md) | [🇪🇸 Español](./README.es.md)

BlueNotebook es una aplicación de diario y toma de notas diseñada para quienes aprecian la potencia y la portabilidad de Markdown, con una interfaz gráfica rica y herramientas de organización avanzadas. Este documento analiza sus funciones en cuatro capas superpuestas, desde la herramienta de escritura básica hasta la plataforma de gestión del conocimiento.

![BlueNotebook](docs/Screencopy/V4.2.5_MainPageEn.jpg)

![Bluenotebook_the_writing_experience](docs/Bluenotebook_the_writing_experience.png)

### Nivel 1: El Editor - El Corazón de la Experiencia de Escritura

Este nivel se refiere al entorno de escritura inmediato: la capacidad de escribir y dar formato al texto de manera eficaz.

#### Funciones Actuales

*   **Editor Markdown Completo**: el núcleo de la aplicación es un editor de texto con resaltado de sintaxis en tiempo real para todos los elementos Markdown (títulos, listas, negrita, cursiva, código, enlaces, etc.).
*   **Vista Previa HTML Instantánea**: un panel de vista previa (`F5`) muestra el resultado final del documento y se actualiza casi al instante mientras escribe.
*   **Personalización Visual Avanzada**: el aspecto del editor se puede personalizar por completo en las Preferencias, incluidos la fuente, el tamaño y el color de cada elemento de sintaxis (texto, fondo, títulos, listas, código, etiquetas, etc.).
*   **Gestión de Temas**: posibilidad de guardar y cargar temas de colores completos para el editor, para cambiar rápidamente de entorno de trabajo (por ejemplo, "Classic Light", "Classic Dark").
*   **Menús de Formato Accesibles**: un menú de formato completo y un menú contextual (clic derecho) permiten aplicar estilos rápidamente sin memorizar toda la sintaxis Markdown.
*   **Ayudas a la Edición**:
    *   **Numeración de líneas**: opcional, para orientarse en documentos largos.
    *   **Zoom dinámico**: `Ctrl + Rueda del ratón` para ajustar el tamaño del texto al vuelo.
    *   **Limpieza de párrafo**: una función para unir líneas y eliminar espacios superfluos, muy útil después de copiar y pegar.

### Nivel 2: El Diario - La Dimensión Temporal

Este nivel se centra en la función principal de BlueNotebook: llevar un diario cronológico.

#### Funciones Actuales

*   **Una Nota por Día**: el concepto central es un archivo por día, llamado `AAAAMMDD.md`. Esto garantiza la sencillez y la portabilidad de los datos.
*   **Navegación Temporal**: el panel de navegación (`F6`) contiene un calendario en el que se destacan los días con una nota. Un clic abre la nota correspondiente. Los botones para ir al día anterior, al siguiente y a hoy facilitan la navegación secuencial.
*   **Gestión Inteligente del Guardado**: al guardar (`Ctrl+S`), si la nota del día ya existe, la aplicación propone añadir el contenido nuevo al final, lo que resulta ideal para completar sus ideas a lo largo del día.
*   **Copia de Seguridad y Restauración Completas**: herramientas integradas permiten crear un archivo `.zip` de todo el diario (notas, imágenes, adjuntos) y restaurarlo de forma segura (el diario actual se guarda antes de ser reemplazado).
*   **Exportación del Diario**: posibilidad de exportar una selección de notas (por intervalo de fechas o por etiqueta) a formatos profesionales como **PDF** (paginado, con portada) y **EPUB** (con índice, portada e imágenes integradas).

### Nivel 3: La Toma de Notas - Enriquecer el Contenido

Este nivel abarca las herramientas que permiten crear notas ricas y estructuradas, más allá del simple texto.

#### Funciones Actuales

*   **Sistema de Plantillas**:
    *   Crear notas a partir de plantillas predefinidas (`Archivo > Nuevo`).
    *   Guardar la nota actual como una plantilla nueva (`Archivo > Guardar como plantilla...`).
    *   Insertar el contenido de una plantilla en cualquier lugar de una nota existente.
    *   Uso de marcadores de posición dinámicos como `{{date}}` y `{{horodatage}}`.
*   **Gestión de Adjuntos**: una función de adjuntos copia cualquier archivo (PDF, documento, etc.) en una carpeta `attachments/` del diario e inserta un enlace Markdown, lo que garantiza la portabilidad.
*   **Integraciones Externas**: el menú «Integraciones» permite enriquecer las notas con contenido dinámico:
    *   **Mapas**: inserción de mapas estáticos a partir de coordenadas GPS o de una traza GPX.
    *   **Contenido Multimedia**: integración de vídeos de YouTube (con recuperación opcional de la transcripción).
    *   **Datos Contextuales**: adición del tiempo del día, de datos astronómicos (salida y puesta del sol, fase lunar) o de información sobre un libro a partir de su ISBN.
    *   **Datos EXIF**: extracción y visualización de los metadatos de una foto (lugar, fecha, cámara).
*   **Conversión de PDF a Markdown**: herramienta integrada para convertir un documento PDF en texto Markdown editable.

### Nivel 4: La Gestión del Conocimiento - Conectar las Ideas

Este nivel representa la capacidad de la aplicación para ayudar a organizar, encontrar y relacionar la información.

#### Funciones Actuales

*   **Sistema de Etiquetas**: uso de una sintaxis sencilla (`@@etiqueta`) para clasificar la información. Las etiquetas se normalizan (sin distinguir mayúsculas ni acentos) para una mayor coherencia.
*   **Indexación Asíncrona**: al iniciar, un proceso en segundo plano recorre todo el diario para crear un índice de etiquetas, lo que permite búsquedas casi instantáneas sin bloquear la interfaz.
*   **Búsqueda por Etiqueta**: el panel de navegación permite buscar una etiqueta concreta. Los resultados muestran la fecha y el contexto de cada aparición.
*   **Navegación desde los Resultados**: un doble clic en un resultado abre la nota correspondiente y coloca el cursor **directamente en la línea donde se encontró la etiqueta**.
*   **Descubrimiento Visual**:
    *   **Nube de Etiquetas**: muestra las etiquetas más usadas y ofrece una visión general de los temas principales del diario. Un clic en una etiqueta inicia una búsqueda.
    *   **Esquema del documento** (`F7`): muestra una vista jerárquica de los títulos del documento actual, para navegar rápidamente por notas largas y estructuradas.
*   **Lector de Documentos Integrado**: el panel de lectura (`F8`) permite mostrar documentos EPUB y PDF junto al editor, lo que facilita la toma de notas a partir de fuentes externas.

#### Gestión de Tareas: el Ciclo de Vida de un TODO

Una tarea es simplemente una línea de la nota que contiene la etiqueta `@@TODO`, por lo que puede leerse y modificarse en cualquier editor de texto.

| Etapa | En BlueNotebook | Línea en la nota |
|---|---|---|
| **Crear** | Tres formas, descritas más abajo | `- [ ] @@TODO Comprar pan` |
| **Seguir** | Panel TODO (`F4`): todas las tareas del diario. Un doble clic abre la nota en la línea correcta | *sin cambios* |
| **Completar** | Clic derecho en la tarea > «✅ Hecho» | `- [x] @@DONE Comprar pan` |
| **Encontrar** | Búsqueda de la etiqueta `@@DONE` en el panel de navegación | *sin cambios* |

**Tres formas de crear una tarea:**

*   **Desde un texto existente**: en una nota del diario, seleccione una o varias palabras y haga clic derecho > «Convertir en tarea TODO» (`Ctrl+Shift+T`). La tarea se añade a la sección TODO de la nota abierta y el texto original permanece en su sitio. Cada línea seleccionada se convierte en una tarea.
*   **Desde el panel TODO**: clic derecho > «Añadir una tarea @@TODO». La tarea se añade a la nota de hoy, que se crea si es necesario, aunque esté leyendo otra nota.
*   **Con el teclado**: escriba `@@TODO` en una nota del diario y guárdela; después, haga clic en el título del panel TODO para actualizar la lista.

La aplicación guarda la nota y actualiza las listas cada vez que se añade o se completa una tarea con los menús. Si la nota abierta contiene cambios sin guardar, antes se pide confirmación.

---

**Documentación de BlueNotebook**

[🇺🇸 🇬🇧 BlueNotebook Functional Documentation](./docs/functional_documentation_en.md)

[🇺🇸 🇬🇧 BlueNotebook Technical Documentation](./docs/technical_documentation.md)

[🇺🇸 🇬🇧 BlueNotebook Online Help](./bluenotebook/resources/html/online_help.md)

[🇫🇷 🇨🇦 BlueNotebook Documentation Fonctionnelle](./docs/documentation_fonctionnelle.md)

[🇫🇷 🇨🇦 BlueNotebook Documentation Technique](./docs/documentation_technique.md)

[🇫🇷 🇨🇦 BlueNotebook Aide en ligne - French](./bluenotebook/resources/html/aide_en_ligne.md)

[🇪🇸 BlueNotebook Documentación Funcional](./docs/documentacion_funcional_es.md)

[🇪🇸 BlueNotebook Ayuda en línea - Spanish](./bluenotebook/resources/html/ayuda_en_linea.md)

## Instalar y ejecutar BlueNotebook

Hay varios paquetes disponibles para Linux: AppImage, Flatpak local e imagen Docker (Docker Hub y GitHub Packages).

También hay disponible un instalador para Windows.

La lista completa está en la página de versiones: <https://github.com/lephotographelibre/BlueNotebook/releases>.

## **Capturas de pantalla**

El editor Markdown y el esquema del documento ![BlueNotebook](docs/Screencopy/V4.2.6_Editor_english.jpg)

El diario y el gestor de tareas en Linux ![BlueNotebook](docs/Screencopy/V4.2.6_Journal_english.jpg)

El lector EPUB/PDF integrado ![BlueNotebook](docs/Screencopy/V4.2.6_Reader_english.jpg)

La gestión de las notas ![BlueNotebook](docs/Screencopy/V4.2.6_Note-taking_english.jpg)

El editor Markdown en Windows ![BlueNotebook](docs/Screencopy/V4.1.0_Windows_Editor_English.jpg)

La gestión de las notas en Windows ![BlueNotebook](docs/Screencopy/V4.1.0_Windows_Notes_English.jpg)

## **Licencia**

BlueNotebook es software libre, distribuido bajo la licencia GNU GPL versión 3 o posterior. Solo el texto en inglés que figura a continuación tiene validez legal.

This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with this program.  If not, see <https://www.gnu.org/licenses/>.

Copyright (C) 2025-2027 Jean-Marc DIGNE
