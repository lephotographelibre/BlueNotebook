## BlueNotebook: Análisis Funcional por Niveles

### Introducción

BlueNotebook es una aplicación de diario y toma de notas diseñada para quienes aprecian la potencia y la portabilidad de Markdown, con una interfaz gráfica rica y herramientas de organización avanzadas. Este documento analiza sus funciones en cuatro capas superpuestas, desde la herramienta de escritura básica hasta la plataforma de gestión del conocimiento.

---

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

#### Posibles Mejoras (Lo que podría añadirse)

*   **Corrector Ortográfico**: integración de un corrector ortográfico en tiempo real para subrayar las erratas.
*   **Autocompletado**: autocompletado de etiquetas (`@@...`) o incluso de bloques de texto recurrentes (snippets).
*   **Edición de Tablas Mejorada**: un asistente visual para crear y modificar tablas Markdown, que pueden resultar tediosas de gestionar a mano.
*   **Modos de Escritura**:
    *   **Modo Concentración**: atenúa el texto que no está en el párrafo o la frase que se está editando.
    *   **Modo Máquina de escribir**: mantiene la línea activa siempre en el centro de la pantalla.

---

### Nivel 2: El Diario - La Dimensión Temporal

Este nivel se centra en la función principal de BlueNotebook: llevar un diario cronológico.

#### Funciones Actuales

*   **Una Nota por Día**: el concepto central es un archivo por día, llamado `AAAAMMDD.md`. Esto garantiza la sencillez y la portabilidad de los datos.
*   **Navegación Temporal**: el panel de navegación (`F6`) contiene un calendario en el que se destacan los días con una nota. Un clic abre la nota correspondiente. Los botones para ir al día anterior, al siguiente y a hoy facilitan la navegación secuencial.
*   **Gestión Inteligente del Guardado**: al guardar (`Ctrl+S`), si la nota del día ya existe, la aplicación propone añadir el contenido nuevo al final, lo que resulta ideal para completar sus ideas a lo largo del día.
*   **Copia de Seguridad y Restauración Completas**: herramientas integradas permiten crear un archivo `.zip` de todo el diario (notas, imágenes, adjuntos) y restaurarlo de forma segura (el diario actual se guarda antes de ser reemplazado).
*   **Exportación del Diario**: posibilidad de exportar una selección de notas (por intervalo de fechas o por etiqueta) a formatos profesionales como **PDF** (paginado, con portada) y **EPUB** (con índice, portada e imágenes integradas).

#### Posibles Mejoras (Lo que podría añadirse)

*   **Gestión de Varios Diarios**: permitir definir varios directorios de diario y cambiar fácilmente de uno a otro (por ejemplo, "Diario Personal", "Diario de Proyecto").
*   **Cifrado**: opción para cifrar notas concretas o todo el diario con una contraseña, para una mayor confidencialidad.
*   **Estadísticas del Diario**: un panel con estadísticas sobre la actividad de escritura (palabras por día, días consecutivos de escritura, etiquetas más usadas en un período, etc.).
*   **Vista "Tal día como hoy"**: una función que muestra las notas escritas en la misma fecha en años anteriores.

---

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

#### Posibles Mejoras (Lo que podría añadirse)

*   **Web Clipper**: una extensión de navegador o una función "Importar desde una URL" que capture el contenido de una página web y lo convierta en Markdown limpio.
*   **Grabación de Audio**: posibilidad de grabar notas de voz cortas e integrarlas en una nota como archivo de audio en el que se puede hacer clic.
*   **Dibujo y Esquemas**: integración de un pequeño lienzo para dibujar esquemas sencillos a mano e insertarlos como imágenes.

---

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

#### Posibles Mejoras (Lo que podría añadirse)

*   **Enlaces Bidireccionales (Backlinks)**: la función estrella de las herramientas de "segundo cerebro" como Obsidian o Roam. Para cada nota, mostrar una sección con todas las notas que enlazan a ella.
*   **Vista de Grafo (Graph View)**: una representación visual del diario como una red de nodos (las notas) y enlaces, que permite descubrir conexiones inesperadas entre las ideas.
*   **Búsqueda Avanzada**: un motor de búsqueda más potente con operadores booleanos (`tag:proyecto AND NOT tag:archivo`), búsqueda por intervalo de fechas o búsqueda en el contenido de los adjuntos (PDF, etc.).
*   **Transclusión (Inclusión de Bloques)**: la capacidad de integrar (y mostrar) un bloque de texto de otra nota directamente en la nota actual, manteniendo el contenido sincronizado.
