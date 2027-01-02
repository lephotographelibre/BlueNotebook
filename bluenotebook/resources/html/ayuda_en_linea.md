## 1. Introducción

¡Bienvenido a BlueNotebook! Esta guía le explica cómo usar la aplicación para llevar su diario personal en Markdown y gestionar sus notas y los documentos asociados.

BlueNotebook es un editor de texto sencillo que le permite concentrarse en la escritura. Usa la sintaxis Markdown y muestra una vista previa de su documento en tiempo real.

Sus funciones avanzadas de búsqueda y navegación permiten encontrar rápidamente información en las distintas notas diarias, gracias a las etiquetas y a una indexación automática.

Las funciones de gestión de documentos le permiten gestionar, junto a las notas cronológicas del diario, documentos Markdown y PDF, libros EPUB, mapas e imágenes. Poco a poco formarán su base de conocimiento personal, integrada en el diario mediante enlaces, marcadores y archivos adjuntos.

### Primer inicio

La primera vez que inicia BlueNotebook (cuando no existe ningún archivo de configuración), aparece automáticamente una pantalla de bienvenida que le guía en la configuración inicial. En ella puede definir los ajustes esenciales antes de empezar a usar la aplicación.

#### Configuración inicial

La pantalla de primer inicio muestra el logotipo de BlueNotebook y le propone configurar tres ajustes principales:

#### 1. Idioma de la aplicación

Elija el idioma de la interfaz de la aplicación:

- **Inglés** (English)
- **Francés** (Français)
- **Español**


Esta elección determina el idioma de todos los menús, cuadros de diálogo y mensajes de la aplicación. Podrá cambiar este ajuste más adelante en `Archivo > Preferencias... > General`.

**Nota:** si elige un idioma distinto del de su sistema, tendrá que reiniciar la aplicación para que se aplique el cambio.

#### 2. Directorio del diario

Defina la ubicación donde se guardarán todas sus notas, imágenes y archivos adjuntos:

- **Ubicación predeterminada:** `~/BlueNotebookJournal` (en su directorio personal)
- **Personalización:** haga clic en el botón **«Elegir...»** para seleccionar otra ubicación. La carpeta `BlueNotebookJournal` se creará automáticamente en la ubicación elegida.


Las subcarpetas necesarias (`notes`, `images`, `attachments`, `gpx`) se crearán automáticamente al validar.

**Importante:** si la carpeta elegida ya existe y no está vacía, la aplicación le pedirá confirmación antes de usarla como diario.

#### 3. Directorio de copias de seguridad

Elija dónde se guardarán las copias de seguridad de su diario (creadas con `Archivo > Copia de seguridad del diario...`):

- **Ubicación predeterminada:** `~/BlueNotebookBackup` (en su directorio personal)
- **Personalización:** haga clic en el botón **«Elegir...»** para seleccionar otra ubicación. La carpeta `BlueNotebookBackup` se creará automáticamente en la ubicación elegida.


Este directorio se propondrá de forma predeterminada en sus próximas copias de seguridad manuales del diario.

#### Validación e inicio

Cuando haya terminado, haga clic en el botón **«Finalizar»**, en la parte inferior derecha de la ventana. BlueNotebook hará lo siguiente:

1. Crear los directorios necesarios
2. Guardar sus ajustes en el archivo de configuración
3. Mostrar un mensaje de confirmación
4. Iniciar la aplicación (o pedirle que la reinicie si ha cambiado de idioma)


¡Ya puede usar BlueNotebook y empezar a escribir su primera nota!

## 2. La interfaz principal

La interfaz está dividida en varios paneles para adaptarse a su forma de trabajar:

- **Panel «TODO» (`F4`):** situado en el extremo izquierdo, muestra siempre la lista de tareas `@@TODO` del diario, aunque el panel «Navegación» muestre otra búsqueda.
- **Panel «Notas» (`F9`):** situado a la izquierda, justo después del panel «TODO», es un gestor de archivos potente e integrado, pensado para organizar todos los documentos asociados a las notas de su diario.
- **Panel «Navegación» (`F6`):** contiene el calendario, las herramientas de búsqueda y la nube de etiquetas.
- **Panel «Esquema del documento» (`F7`):** muestra la estructura de los títulos (`#`, `##`, etc.) de la nota actual. Haga clic en un título para ir a él al instante.
- **El editor:** la zona central donde escribe su texto en Markdown. Este panel siempre está visible.
- **La vista previa HTML (`F5`):** muestra el resultado final de su texto, con formato, en tiempo real.
- **El lector (`F8`):** un panel dedicado a la lectura de documentos (EPUB, PDF).


Justo debajo de la barra de menús, una **barra de herramientas de paneles** le permite mostrar u ocultar rápidamente estos paneles con los botones **TODO**, **Notas**, **Navegación**, **Esquema**, **Editor**, **Vista previa** y **Lector**. Abrir o cerrar un panel de esta forma solo vale para la sesión actual: al iniciar, se abren los paneles marcados en `Archivo > Preferencias... > Paneles`. También puede usar los atajos de teclado (`F4`, `F5`, `F6`, `F7`, `F8`, `F9`).

La **barra de estado**, en la parte inferior de la ventana, es una valiosa fuente de información. De izquierda a derecha encontrará:

- El nombre del **archivo actual** (ej.: `20250920.md`).
- Un indicador de modificación (`●`), que aparece si su trabajo no está guardado.
- Estadísticas de su documento (líneas, palabras, caracteres).
- En el extremo derecho, la ruta de la **carpeta de su diario** y las **estadísticas de indexación**.
 Haga clic en estas últimas para volver a indexar las etiquetas manualmente, lo que resulta útil si ha modificado archivos fuera de la aplicación.


## 3. El concepto de «nota del día»

BlueNotebook se organiza en torno a un concepto sencillo pero potente: su diario es una carpeta de su ordenador y cada día es un archivo de texto.

### La nota del día

En cada inicio, BlueNotebook busca en la carpeta de su diario un archivo correspondiente a la fecha del día, con un nombre en formato `AAAAMMDD.md` (por ejemplo, `20250920.md`). Si el archivo existe, lo abre automáticamente. Si no, le presenta una página nueva en blanco, lista para convertirse en la entrada del día.

### Guardar

Al guardar (`Archivo > Guardar en el diario` o `Ctrl+S`), el resultado depende del documento mostrado:

- **Nota ya guardada:** el archivo se sustituye de inmediato por el contenido del editor.
- **Documento nuevo, sin nota del día:** se guarda como nota del día.
- **Documento nuevo, cuando la nota del día ya existe:** BlueNotebook le propone **añadirlo al final** de esa nota, **reemplazar** la nota o cancelar. «Reemplazar» borra el contenido de la nota del día, incluidas sus tareas.

## 4. Gestionar y usar las plantillas

Las plantillas son estructuras de notas ya rellenadas que le permiten empezar a trabajar rápidamente. Con BlueNotebook puede crear, usar e insertar estas estructuras recurrentes.

### Usar una plantilla para una nota nueva

Cuando crea un documento con `Archivo > Nuevo` (`Ctrl+N`), se abre un cuadro de diálogo que le propone:

- **Crear un archivo en blanco:** para empezar con una página en blanco.
- **Usar una plantilla:** una lista desplegable presenta todas las plantillas disponibles (archivos `.md`) de la carpeta `resources/templates/`. Al elegir una plantilla, la nota nueva se rellena con su contenido.


Para la nota del día, la plantilla propuesta por defecto depende del idioma de la aplicación: `[es-ES]default.md` en español, `[Fr]Page_Journal_Standard.md` en francés y `[en-US]default.md` en inglés.

**Nota:** las demás plantillas incluidas están en francés o en inglés. Puede crear las suyas en español como se explica a continuación.

### Crear sus propias plantillas

¿Usa a menudo la misma estructura de nota? ¡Conviértala en plantilla!

1. Redacte o abra la nota que desea usar como plantilla.
2. Vaya al menú `Archivo > Guardar como plantilla...`.
3. Se abre un cuadro de diálogo para que dé un nombre a la plantilla (por ejemplo, `informe_semanal.md`).
4. Valide. La plantilla queda guardada y estará disponible en la lista al crear una nota nueva.


### Insertar una plantilla en una nota existente

¿Necesita añadir una sección estructurada (como el acta de una reunión) en medio de la nota del día?

- Coloque el cursor donde desea insertar el contenido.
- Vaya al menú `Edición > Insertar una plantilla...`.
- Elija la plantilla en el cuadro de diálogo. Su contenido se insertará en la posición del cursor.


### Marcadores de posición dinámicos

Para que sus plantillas sean aún más potentes, puede usar marcadores de posición que se reemplazan automáticamente al usar la plantilla. Sus nombres están en francés y deben escribirse tal cual:

- `{{date}}`: se reemplaza por la fecha completa del día (ej.: «Martes 28 De Octubre De 2025»).
- `{{horodatage}}`: se reemplaza por la hora actual (ej.: «14:32»).


¡No dude en modificar las plantillas existentes o en crear las suyas para adaptar BlueNotebook a sus necesidades!

## 5. Navegación por el diario

El panel «Navegación» (`F6`) le ofrece varias herramientas para viajar en el tiempo a través de sus notas.

- **El calendario:** los días que tienen una nota aparecen destacados. Haga clic en una fecha para abrir la nota correspondiente.
- **Botones de navegación:** justo encima del calendario, los botones `◀️ Anterior` y `Siguiente ▶️` le llevan a la nota existente más cercana, mientras que `📅 Hoy` le devuelve a la nota del día.


### 5.1 Accesos rápidos

Dos botones le permiten navegar rápidamente por su diario:

- **Botón «📅 Hoy»:** vuelve al instante a la nota del día. Muy práctico para regresar al presente después de consultar notas antiguas.
- **Botón «📅 Mañana»:** va a la nota del día siguiente. Útil para planificar el día siguiente.


*Nota:* estos dos botones se encuentran en el extremo derecho de la barra de herramientas.

## 6. Gestión de imágenes y archivos adjuntos

### 6.1 Insertar un marcador

La función «Marcador» le permite crear enlaces enriquecidos a páginas web. BlueNotebook comprueba la URL, obtiene el título de la página y genera un enlace Markdown con formato.

#### ¿Cómo funciona?

1. **Iniciar la acción:** vaya a `Insertar > 🔖 Marcador` o haga clic derecho en el editor y elija `Enlaces > 🔖 Marcador`.
2. **Selección de la URL:**
  - Si ya ha seleccionado una URL en el editor, se usará automáticamente.
  - Si no, se abrirá un cuadro de diálogo para que introduzca la URL.
3. **Comprobación y formato:** la aplicación comprueba la URL en segundo plano. Si es válida, se inserta un enlace con formato.   - Si se encuentra un título de página: `🔖 [Bookmark | Título de la página - URL](URL)`
  - Si no se encuentra ningún título: `🔖 [Bookmark | URL](URL)`


### 6.2 Insertar imágenes

Para garantizar que su diario siga siendo completo y portátil, BlueNotebook gestiona de forma sólida e inteligente las imágenes que inserta, tanto si proceden de su ordenador como de una URL remota.

#### El proceso automático

Cuando usa `Insertar > Imagen` (`Ctrl+Shift+I`), la aplicación realiza siempre las siguientes acciones en segundo plano:

1. **Copia sistemática en el diario:** tanto si selecciona un archivo local como una URL remota, la imagen se copia siempre en el directorio `images/` de su diario.
2. **Cambio de nombre con marca de tiempo:** para evitar conflictos y conservar un rastro cronológico, la imagen copiada recibe un nombre en formato `AAAAMMDDHHMMSS_nombre_original.extensión`. Por ejemplo, `foto.jpg` se convierte en `20251026103000_foto.jpg`.
3. **Generación de Markdown en el que se puede hacer clic:** el código Markdown generado tiene la forma `[![alt_text](ruta/image.jpg)](ruta/image.jpg)`. En la vista previa HTML, al hacer clic en la imagen se abre en grande en su navegador.
4. **Visualización optimizada:** las imágenes insertadas en Markdown se redimensionan automáticamente para no superar los 600 px de ancho o de alto en la vista previa, conservando sus proporciones.


### Las ventajas

- **Portabilidad:** su diario es totalmente autónomo. Puede mover o copiar la carpeta de su diario a otro ordenador y todas sus imágenes se seguirán mostrando, porque están incluidas.
- **Seguridad:** la imagen original de su ordenador no se modifica.
- **Durabilidad:** los enlaces a imágenes de Internet ya no corren el riesgo de «romperse» si el sitio remoto desaparece.
- **Organización:** todos los recursos visuales de su diario están centralizados en una sola carpeta.


### 6.3 Gestión de los archivos adjuntos

Además de las imágenes, BlueNotebook le permite adjuntar a sus notas otros tipos de archivos (PDF, documentos, archivos comprimidos, etc.). Esta función está pensada para centralizar en un solo lugar todos los recursos relacionados con su diario.

#### ¿Cómo insertar un archivo adjunto?

1. Coloque el cursor donde desea insertar el enlace al archivo adjunto.
2. Vaya al menú `Insertar > 📎 Archivo adjunto`.
3. Se abrirá un cuadro de diálogo en el que puede:
  - Pegar una **URL** de un archivo remoto (ej.: un PDF en línea).
  - Hacer clic en **«Examinar...»** para seleccionar un archivo de su ordenador.


#### ¿Qué ocurre en segundo plano?

Al validar, BlueNotebook realiza varias acciones para garantizar la portabilidad de su diario:

- **Creación de una carpeta específica:** se crea una carpeta llamada `attachments` en la raíz del directorio de su diario (si aún no existe).
- **Copia y cambio de nombre:** el archivo seleccionado (local o remoto) se copia en la carpeta `attachments`. Para una mejor organización, recibe automáticamente un nombre en formato `AAAAMMDD_nombre_original.extensión`, donde `AAAAMMDD` es la fecha de la nota en la que inserta el archivo adjunto.
- **Inserción de un enlace Markdown:** se inserta un enlace con formato en el editor, por ejemplo:  
`📎 [Attachement | 20251026_informe.pdf](attachments/20251026_informe.pdf)`


Gracias a este sistema, aunque mueva la carpeta de su diario a otro ordenador, todos los enlaces a sus archivos adjuntos seguirán funcionando, porque los archivos están guardados en el propio diario.

### 6.4 Insertar imágenes con datos EXIF

Para enriquecer sus notas, sobre todo en un diario de viaje, BlueNotebook puede extraer y mostrar los datos EXIF (Exchangeable image file format) contenidos en sus fotos.

#### ¿Cómo funciona?

1. Use el menú `Insertar > Imagen` para elegir una imagen local.
2. Después de elegir el tamaño de la imagen, la aplicación analiza el archivo.
3. Si encuentra datos EXIF pertinentes (coordenadas GPS, fecha, modelo de cámara, etc.), un cuadro de diálogo le preguntará: **«¿Desea insertarlos debajo de la imagen?»**
4. Si acepta, se añadirá debajo de la imagen una línea de metadatos en formato Markdown, que presenta la información de forma compacta y legible.


#### ¿Qué información se muestra?

Si está disponible en la imagen, podrá ver:

- **Lugar:** la ciudad o el pueblo se obtiene automáticamente a partir de las coordenadas GPS.
- **Coordenadas GPS:** con un enlace directo a OpenStreetMap.
- **Fecha y hora** de la toma.
- **Información técnica:** modelo de la cámara, apertura, velocidad, focal y sensibilidad ISO.


Esta función convierte una simple imagen en una ficha de información completa, perfecta para recordar los detalles de cada momento capturado.

### 6.5 Gestión inteligente de los archivos locales

#### Insertar enlaces locales y remotos

El menú `Insertar > 🔗 Enlace` le permite crear enlaces no solo a sitios web, sino también a cualquier archivo local de su ordenador, garantizando a la vez la portabilidad de su diario.

##### ¿Cómo crear un enlace?

1. Vaya al menú `Insertar > 🔗 Enlace`. Se abre un cuadro de diálogo.
2. **Para un enlace web:** rellene el campo «Texto del enlace» y pegue la URL (`http://...`) en el campo «URL o ruta».
3. **Para un archivo local:**
  - Haga clic en el botón **«Examinar...»**. Se abrirá un selector de archivos, situado de forma predeterminada en la raíz de su diario.
  - Seleccione cualquier archivo (documento, imagen, nota, etc.). El campo «Texto del enlace» se rellenará automáticamente con el nombre del archivo.


##### Gestión de la portabilidad

- **Si el archivo ya está en su diario:** se crea un enlace relativo. Su diario sigue siendo portátil.
- **Si el archivo está fuera de su diario:** un cuadro de diálogo le preguntará si desea copiarlo en el diario. Si acepta, podrá elegir una carpeta de destino (de forma predeterminada `notes/` o `attachments/`). El archivo se copiará en ella y se creará un enlace relativo. Así nunca perderá un enlace si mueve su diario.


El enlace generado para un archivo local tiene el siguiente formato: `🔗 [[[Texto del enlace]]](ruta/relativa/al/archivo)`. El emoji 🔗 le permite identificar de un vistazo los enlaces a archivos locales, y el editor reconoce la sintaxis `[[[...]]]` para el resaltado de sintaxis, sin que deje de ser un enlace plenamente funcional en la vista previa.

Esta función le permite enlazar entre sí sus notas, documentos de referencia e imágenes de forma sencilla y sólida.

#### Comportamiento inteligente al abrir enlaces locales

Cuando hace clic en un enlace local en la vista previa HTML, BlueNotebook abre el archivo según su tipo. Por motivos de seguridad, siempre se le pide confirmación antes de abrirlo.

| Tipo | Extensión | Acción | Confirmación | Ventana |
| --- | --- | --- | --- | --- |
| **Markdown** | `.md`, `.markdown` | Se abre en el editor | ✓ | Editor principal |
| **PDF** | `.pdf` | Se abre en el lector de PDF/EPUB | ✓ | Panel Lector |
| **Imagen** | `.jpg`, `.png`, `.gif`, `.bmp`, `.svg`, `.webp` | Se abre en el visor de imágenes | ✓ | Ventana aparte |
| **HTML** | `.html`, `.htm` | Se abre en el visor de documentos | ✓ | Ventana aparte |


Este comportamiento garantiza una navegación fluida entre los distintos tipos de documentos de su diario. Tanto si trabaja con notas Markdown como si consulta PDF de referencia, imágenes o páginas HTML, BlueNotebook selecciona automáticamente la mejor interfaz para cada tipo de contenido.

## 7. El panel Lector (EPUB y PDF)

BlueNotebook integra un potente lector de documentos que le permite consultar libros en formato **EPUB** y documentos **PDF** directamente junto a sus notas. Es la herramienta ideal para investigar, tomar notas a partir de fuentes o simplemente leer.

### Activación y apertura

- **Activación:** haga clic en el botón **«Lector»** de la barra de herramientas de paneles o use el atajo `F8`.
- **Abrir un documento:** vaya al menú `Archivo > Abrir...` para seleccionar un archivo `.epub` o `.pdf` de su ordenador.
- **Comportamiento inteligente:** si activa el panel «Lector» sin que haya ningún documento cargado, la aplicación le pedirá automáticamente que elija uno. La aplicación también recuerda el último documento abierto para volver a cargarlo en el próximo inicio.


### Funciones del lector

El panel Lector está dividido en dos partes: el índice a la izquierda y la zona de lectura a la derecha.

- **Navegación múltiple:** navegue por el documento haciendo clic en un capítulo del **índice**, usando la **lista desplegable** situada debajo del texto o con los botones **◀◀ Inicio**, **◀**, **▶** y **Fin ▶▶**.
- **Búsqueda integrada:** use la barra de búsqueda de la parte superior para encontrar texto en todo el documento. Los botones «Siguiente» y «Anterior» le permiten recorrer las coincidencias, que aparecen resaltadas.
- **Selección de texto y copia:** puede seleccionar texto con el ratón en los documentos EPUB y PDF. Al hacer clic derecho se abre un menú contextual con opciones para copiar el texto seleccionado o seleccionarlo todo. En los PDF, también puede copiar el texto de la página entera.
- **Gestión de las imágenes:** si hace clic derecho en una imagen (en un EPUB o un PDF), el menú contextual le propone guardarla (convertida a JPEG de forma predeterminada) o copiarla al portapapeles. La aplicación recuerda la última carpeta utilizada.
- **Optimización del espacio:** haga clic en el botón `◀` o `▶`, a la izquierda de la barra de búsqueda, para ocultar o mostrar el índice y ampliar el espacio de lectura.
- **Información contextual:** el título del documento, su autor y su posición actual (Capítulo: X / Y) se muestran de forma permanente.
- **Zoom dinámico:** mantenga pulsada la tecla `Ctrl` y use la **rueda del ratón** para ampliar o reducir la página.


## 8. La gestión de las notas (explorador de archivos)

El panel «Notas» (`F9`), situado a la izquierda, justo después del panel «TODO», es un auténtico explorador de archivos integrado en BlueNotebook, pensado para organizar todos los documentos, ideas y recursos que no están vinculados a una fecha concreta. Convierte su diario en un verdadero «segundo cerebro».

#### Funciones clave del panel «Notas»

- **Exploración de archivos:** muestra una vista en árbol de la carpeta especial `notes/` de su diario. En ella puede crear una jerarquía de subcarpetas para organizar sus proyectos, investigaciones o colecciones de documentos. El ancho del panel se puede ajustar a sus necesidades.
- **Filtrado inteligente:** la vista solo muestra los tipos de archivos pertinentes:
  - **Texto:** `.md`, `.txt`
  - **Documentos:** `.pdf`, `.epub`, `.html` (se puede abrir en el editor)
  - **Multimedia:** imágenes (`.jpg`, `.png`), vídeos (`.mp4`) y audio (`.mp3`).
- **Personalización visual:**
  - **Color de las carpetas:** haga clic derecho en una carpeta y elija `🎨 Color de la carpeta` para distinguirla visualmente con uno de los 10 colores. La elección se guarda.
  - **Zoom:** mantenga pulsada la tecla `Ctrl` y use la rueda del ratón para aumentar o reducir el tamaño del texto del árbol.
- **Persistencia:** la aplicación recuerda la última carpeta seleccionada y la vuelve a abrir automáticamente en el próximo inicio.


### 8.1 Búsqueda y ordenación

Para moverse mejor por sus notas, el panel incluye herramientas de búsqueda y ordenación.

- **Barra de búsqueda:** situada en la parte superior del panel, le permite filtrar el árbol. La búsqueda no distingue mayúsculas ni acentos. Pulse `Intro` o el botón «Buscar» para aplicar el filtro. Un botón de borrado restablece la vista.
- **Ordenación por columna:** haga clic en los encabezados de las columnas («Nombre», «Tamaño», «Última modificación») para ordenar los archivos y las carpetas. Un segundo clic en el mismo encabezado invierte el orden.


### 8.2 Mostrar las columnas de detalles

De forma predeterminada, solo se muestra el nombre de los archivos. Puede mostrar información adicional:

- Use el atajo de teclado `Ctrl+M` para mostrar u ocultar las columnas «Tamaño», «Tipo» y «Última modificación».


### 8.3 Operaciones con archivos y carpetas (menú contextual)

Al hacer clic derecho en el panel «Notas» se abre un menú contextual que se adapta a lo que haya seleccionado.

**En una carpeta:**

- **`Nueva nota...`:** crea un archivo `.md`, le pide un nombre y lo abre en el editor.
- **`Crear una subcarpeta...`:** crea un directorio nuevo dentro de la carpeta seleccionada.
- **`Importar un archivo...`:** copia un archivo de su ordenador, o lo descarga desde una URL, en la carpeta seleccionada.
- **`Importar PDF -> Markdown` / `Importar HTML -> Markdown`:** convierte un documento y guarda el resultado en la carpeta seleccionada.
- **`Expandir todo` / `Contraer todo`:** expande o contrae todo el árbol de una carpeta.
- **`Cortar` / `Copiar` / `Pegar`:** gestione sus archivos con las operaciones habituales del portapapeles.
- **`Cambiar nombre...` / `Eliminar...`:** al eliminar se muestra una confirmación que le avisa si la carpeta no está vacía y cuántos elementos contiene.


**En un archivo:**

- **`Abrir`:** abre el archivo en el panel adecuado (Editor, Lector) o, si es multimedia, con la aplicación predeterminada de su sistema.
- Los archivos `.html` se abren directamente en el editor Markdown.
- También están disponibles las opciones `Cortar`, `Copiar`, `Cambiar nombre...` y `Eliminar...`.


**En una zona vacía:**

- **`Crear una carpeta...`:** crea una carpeta nueva en la raíz del directorio `notes/`.
- **`Pegar`:** pega un archivo o una carpeta copiados o cortados previamente.


## 9. Integraciones (el tiempo, YouTube, etc.)

BlueNotebook puede interactuar con servicios externos para enriquecer sus notas. Estas funciones se encuentran en el menú `Integraciones`.

### 9.1 Insertar el tiempo del día

Añada las condiciones meteorológicas actuales a sus notas diarias: perfecto para un cuaderno de bitácora o para dar contexto a sus textos.

1. **Configuración inicial:** antes de usar esta función, debe configurarla.   - Vaya a `Archivo > Preferencias... > Integraciones`.
  - En la sección «Tiempo de Weatherapi.com», introduzca su **Ciudad** y su **Clave API**. Puede obtener una clave API gratuita en el sitio [weatherapi.com](https://www.weatherapi.com).
  - Valide las preferencias. Estos datos se guardan localmente.
2. **Inserción:**
  - Coloque el cursor en el lugar deseado del editor.
  - Vaya al menú `Integraciones > Tiempo de Weatherapi.com`.
  - Se insertará en su nota una línea en formato Markdown con un emoji y la información del tiempo (temperatura, condiciones, viento, humedad).


### 9.2 Integrar un recorrido GPX

Para los aficionados al senderismo, la bicicleta o los viajes, BlueNotebook permite integrar un mapa de su recorrido directamente desde un archivo GPX.

1. Vaya al menú `Integraciones > Recorrido GPX`.
2. Se abre un cuadro de diálogo en el que puede:
  - Pegar una **URL** de un archivo GPX en línea.
  - Hacer clic en **«Examinar...»** para seleccionar un archivo GPX de su ordenador.
3. Elija después el **ancho** de la imagen del mapa en píxeles.
4. La aplicación hará automáticamente lo siguiente:
  - Analizar el archivo GPX para extraer el trazado y la fecha y hora de inicio y fin.
  - Guardar una copia del archivo GPX en la carpeta `gpx/` de su diario.
  - Generar una imagen de mapa estático (`.png`) con el trazado y un marcador de salida, y guardarla en la carpeta `images/`.
  - Insertar un bloque de texto en formato Markdown en su nota.


El resultado es una imagen de su recorrido en la que puede hacer clic para abrir el mapa en OpenStreetMap, con un marcador en el punto de salida. La leyenda contiene el nombre del lugar (con enlace), la fecha y hora de salida y la duración total del recorrido.

### 9.3 Integrar un mapa estático (GPS)

Puede generar e insertar un mapa estático directamente en sus notas a partir de coordenadas GPS. Esta función es ideal para documentar lugares de viaje, excursiones o puntos de interés.

1. Vaya al menú `Integraciones > Mapa GPS`.
2. Un cuadro de diálogo le pedirá la **Latitud** y la **Longitud**. También puede seleccionar un texto con el formato `[46.514, 0.338]` en el editor antes de iniciar la acción para rellenar los campos.
3. Elija después el **ancho** de la imagen del mapa en píxeles.
4. La aplicación hará lo siguiente:
  - Contactar con un servicio de geolocalización para encontrar el nombre del lugar más cercano (ej.: «Ligugé»).
  - Generar una imagen de mapa estático (un archivo `.png`) y guardarla en la carpeta `images/` de su diario.
  - Insertar un bloque de texto en formato Markdown en su nota.


El resultado es una imagen con un enlace a OpenStreetMap (con un marcador en el lugar), acompañada de una leyenda clara que indica las coordenadas y el nombre del lugar, también con enlace.

    [![Mapa de Poitiers...](images/20251026_carte_Poitiers.png)](https://www.openstreetmap.org/...)

    **GPS:** [46.58, 0.34] - [Poitiers](https://www.openstreetmap.org/...)

### 9.4 Integrar un vídeo de YouTube

Puede integrar fácilmente un vídeo o una lista de reproducción de YouTube en sus notas, con una miniatura que enlaza con el sitio de YouTube.

1. Vaya al menú `Integraciones > Vídeo de YouTube`.
2. Si ya ha seleccionado una URL de YouTube (vídeo o lista de reproducción) en el editor, se usará automáticamente.
3. Si no, se abrirá un cuadro de diálogo con el mensaje «Introduzca la URL del vídeo o de la lista de reproducción de YouTube:». Pegue en él su enlace.
4. La aplicación detecta automáticamente si se trata de un vídeo o de una lista de reproducción e inserta un bloque de texto en formato Markdown con:
  - Para un **vídeo**: el título y la miniatura.
  - Para una **lista de reproducción**: el título, el autor, el número de pistas y la miniatura.


**Consejo:** puede activar o desactivar esta función en `Archivo > Preferencias... > Integraciones`.

#### 9.4.1 Obtener la transcripción

Para enriquecer aún más sus notas, BlueNotebook puede obtener automáticamente la transcripción de un vídeo de YouTube, si está disponible.

1. **Proceso automático:** cuando integra un vídeo, la aplicación comprueba en segundo plano si existe una transcripción (en francés o en inglés). Esta búsqueda no bloquea la interfaz, y el mensaje `Obteniendo la transcripción...` aparece en la barra de estado.
2. **Propuesta al usuario:** si se encuentra una transcripción, aparece un cuadro de diálogo: `Existe una transcripción en '{idioma}' para este vídeo. ¿Desea añadirla?`
3. **Inserción con formato:** si acepta, el texto de la transcripción, organizado en párrafos, se añade debajo del bloque del vídeo, precedido del título `**Transcripción del vídeo de YouTube**`.


Esta función es muy útil para tomar notas, buscar palabras clave en un vídeo o conservar por escrito un contenido oral.

**Configuración:** puede controlar esta función en `Archivo > Preferencias... > Integraciones` con la casilla **«Permitir mostrar las transcripciones de vídeos de YouTube en el editor Markdown»**. Esta opción solo está activa si la integración principal de YouTube está permitida.

### 9.5 Insertar la cita del día

**Atención:** este servicio solo está disponible cuando la aplicación está en francés. En español, el menú `Integraciones > Cita del día` muestra el mensaje «Este servicio no está disponible en su idioma.», y la opción «Mostrar la cita del día al iniciar» de las preferencias no tiene efecto.

Cuando la aplicación está en francés:

- **Al iniciar:** si la opción está activada, una ventana muestra la cita del día.
- **Manualmente:** el menú inserta la cita del día (con formato de cita Markdown) en la posición del cursor.


### 9.6 Insertar los datos astronómicos del día

Añada las horas de salida y puesta del sol y la fase de la luna para la ciudad que elija: ideal para un cuaderno de bitácora o para anotar las condiciones del día.

1. **Configuración inicial:** antes de usar esta función, debe configurarla.   - Vaya a `Archivo > Preferencias... > Integraciones`.
  - En el campo «Ciudad para Sol y Luna», introduzca el nombre de su ciudad y haga clic en **«Buscar»**. La aplicación encontrará automáticamente la latitud y la longitud.
  - Valide las preferencias. Estos datos se guardan localmente.
2. **Inserción:**
  - Coloque el cursor en el lugar deseado del editor.
  - Vaya al menú `Integraciones > Astronomía del día`.
  - Se insertará en su nota un bloque de texto en formato Markdown con la información de su ciudad (salida y puesta del sol, fase de la luna).


### 9.7 Convertir un PDF a Markdown

Esta potente integración le permite transformar el texto de un archivo PDF (local o remoto) en un documento Markdown limpio y editable. Es la herramienta perfecta para extraer el contenido de artículos, informes o documentos que desee archivar y consultar en su diario.

1. Vaya al menú `Integraciones > Conversión PDF-Markdown` o haga clic derecho en una carpeta del panel «Notas» y elija `Importar PDF -> Markdown`.
2. Se abre un cuadro de diálogo en el que puede indicar la ruta de un archivo PDF local (con el botón «Examinar...») o pegar la URL de un PDF en línea.
3. Después de validar, la aplicación descarga y analiza el PDF en segundo plano.
4. Al terminar la conversión, el contenido Markdown se carga en el editor o se guarda como un archivo nuevo en la carpeta que haya elegido, listo para modificarlo y anotarlo.


**Nota:** esta función se basa en la biblioteca `pymupdf4llm`. La calidad de la conversión depende de la estructura del PDF original (los PDF basados en texto funcionan mejor que los basados en imágenes).

### 9.8 Convertir una URL/HTML a Markdown

Transforme cualquier página web o archivo HTML local en una nota Markdown limpia y legible. Esta función es ideal para archivar artículos de blog, documentación técnica o cualquier otra página web que desee conservar y anotar.

1. Vaya al menú `Integraciones > Conversión URL(HTML)-Markdown`.
2. Se abre un cuadro de diálogo. Si había seleccionado una URL en el editor, ya aparecerá rellenada. También puede pegar una URL o buscar en su disco un archivo `.html`.
3. Puede ajustar la conversión con varias opciones:
  - **Añadir el título con #:** añade automáticamente el título de la página como título de nivel 1 al principio del documento.
  - **Conservar los enlaces Markdown:** conserva todos los hipervínculos de la página original.
  - **Usar Readability para limpiar:** es la opción más potente. Usa un algoritmo para extraer solo el contenido principal del artículo, eliminando publicidad, menús y otros elementos superfluos.
4. Después de validar, una ventana le pregunta dónde guardar el nuevo archivo `.md` (de forma predeterminada, en la carpeta `notes/` de su diario).
5. El archivo se crea y se abre inmediatamente en el editor, listo para usarlo.


### 9.9 Libro por ISBN — Metadatos de Google Books

Inserte automáticamente en la nota del día una ficha completa de un libro (portada, autor, editorial, resumen, etc.) con solo introducir su ISBN.

Esta función usa la **API de Google Books** (sin clave ni autenticación). Si el libro no se encuentra en Google Books, se **busca automáticamente en Open Library**.

#### Uso

1. Vaya al menú `Integraciones > Libro por ISBN`.
2. Un cuadro de diálogo le pide el ISBN del libro (10 o 13 dígitos, con o sin guiones).
3. Valide. BlueNotebook inicia la búsqueda en segundo plano.
4. Si se encuentra el libro, se inserta en el editor un bloque Markdown con:
  - El **título** del libro (con enlace a la ficha de Google Books u Open Library)
  - La **portada** en miniatura
  - El **autor**, la **editorial**, la **fecha de publicación** y el número de **páginas**
  - El **ISBN-13** (y el ISBN-10 si está disponible)
  - Un **resumen** (limitado a 500 caracteres, con el enlace «Leer más»)
  - La **fuente** utilizada (Google Books u Open Library)


**Nota:** no se necesita ninguna configuración previa. Esta integración funciona sin clave API.

### 9.10 Álbum de música — Metadatos de Discogs

Inserte automáticamente en su nota una ficha completa de un álbum de música (portada, artista, sello, lista de pistas, vídeos de YouTube, etc.) con solo introducir el código de barras del álbum o su identificador de Discogs.

Esta función usa la **API de Discogs**. Se necesita un **token de Discogs**: configúrelo en `Archivo > Preferencias... > Integraciones`, en el campo **DISCOGS TOKEN**.

#### Uso

1. Vaya al menú `Integraciones > Álbum de música Discogs`.
2. Un cuadro de diálogo le pide que introduzca:
  - El **código de barras** del álbum (EAN/UPC, ej.: `5 099703 203226`, con o sin espacios)
  - O el **release ID de Discogs** (ej.: `r29696215`, `[r29696215]` o simplemente `29696215`)
3. Valide. BlueNotebook inicia la búsqueda en segundo plano.
4. Si se encuentra el álbum, se inserta en el editor un bloque Markdown con:
  - La **etiqueta** `@@Musique`, el **nombre del artista** en negrita y el **título del álbum** con enlace a la ficha de Discogs
  - La **portada** del álbum
  - El **sello**, el **formato**, el **país**, el **año de lanzamiento** y el género o los **géneros**
  - La **lista de pistas** en forma de tabla (posición, título, artista, álbum, duración)
  - La **lista de vídeos de YouTube** proporcionados por Discogs


#### Configuración

Antes de usar esta integración, introduzca su token en `Archivo > Preferencias... > Integraciones`, en el campo **DISCOGS TOKEN** (campo de 50 caracteres, con el contenido oculto).

Para obtener un token gratuito, cree una cuenta en [discogs.com](https://www.discogs.com) y vaya a los ajustes para desarrolladores (*Developers settings*) para generar un *Personal access token*.

## 10. Búsqueda y navegación avanzadas por etiquetas

El panel «Navegación» incluye potentes herramientas para encontrar su información: la nube de etiquetas y un campo de búsqueda.

### La nube de etiquetas

Debajo del calendario encontrará la nube de etiquetas:

- **☁️ Nube de etiquetas:** muestra las etiquetas (`@@palabra`) que usa con más frecuencia. Cuanto más frecuente es una etiqueta, más grande aparece.


**Interacción:** haga clic en una etiqueta de la nube para insertarla automáticamente en el campo de búsqueda e **iniciar la búsqueda de inmediato**.

**Atención:** no todas las etiquetas aparecen en la nube, solo las más frecuentes. No obstante, puede buscar cualquier etiqueta escribiéndola directamente en el campo de búsqueda.

### El campo de búsqueda

Situado debajo del calendario, este campo le permite hacer una búsqueda precisa. Está pensado para ser rápido y eficaz.

- **Buscar una etiqueta:** debe empezar su búsqueda con `@@` (ej.: `@@proyecto`).
- **Lista de etiquetas:** haga clic en el botón `▼`, a la derecha del campo, para mostrar la lista de todas sus etiquetas. Al hacer clic en una etiqueta de la lista, se selecciona y la **búsqueda se inicia automáticamente**.
- **Borrar la búsqueda:** haga clic en el icono que aparece a la derecha, dentro del campo, para borrar su contenido.


### El panel de resultados de búsqueda

El panel de resultados siempre está visible en el panel «Navegación», justo debajo de la nube de etiquetas, y ocupa todo el espacio restante. Cada línea corresponde a una coincidencia y tiene dos columnas: «Fecha» y «Texto». El texto mostrado es **todo el final de la línea** donde se ha encontrado la etiqueta. De forma predeterminada, los resultados se ordenan del más reciente al más antiguo (puede invertir el orden haciendo clic en el encabezado «Fecha»).

**Varias etiquetas en la misma línea:** cada etiqueta se indexa por separado. Por ejemplo, la línea `@@TODO @@Darktable Ordenar las fotos` se encuentra al buscar `@@TODO` (texto mostrado: «@@Darktable Ordenar las fotos»), pero también al buscar `@@Darktable` (texto mostrado: «Ordenar las fotos»). Si no hay nada después de la etiqueta, se muestra el texto que la precede: `Comprar pan @@TODO` da «Comprar pan».

**Comportamiento predeterminado y búsqueda:**

- **De forma predeterminada**, si no se ha hecho ninguna búsqueda, este panel muestra la lista de tareas `@@TODO` con el título «✔ Lista de tareas @@TODO».
- En cuanto se **inicia una búsqueda**, el título pasa a ser «🔍 Resultados de la búsqueda» y el panel muestra los resultados correspondientes.
- Si vuelve a buscar la etiqueta `@@TODO`, el título vuelve a ser «✔ Lista de tareas @@TODO».
- La búsqueda mostrada se conserva cuando se actualiza el índice. Vacíe el campo de búsqueda para volver a las tareas `@@TODO`.


**Interacción:** haga doble clic en una línea de resultado para abrir la nota correspondiente **directamente en la línea correcta** en el editor.

**Actualizar el índice:** puede volver a indexar las etiquetas manualmente haciendo clic en:

- El título principal del panel: **«Navegación del diario»**.
- El título del panel de resultados: **«✔ Lista de tareas @@TODO»** o **«🔍 Resultados de la búsqueda»**.


### Gestión de las tareas TODO

Una tarea es simplemente una línea de una nota del diario que contiene la etiqueta `@@TODO`. Pasa por cuatro etapas:

| Etapa | Acción | Línea en la nota |
| --- | --- | --- |
| **Crear** | Con el teclado, desde una selección o desde el panel TODO | `- [ ] @@TODO Comprar pan` |
| **Seguir** | Panel TODO (`F4`) o lista del panel «Navegación» | Sin cambios |
| **Completar** | Clic derecho en la tarea > «✅ Hecho» | `- [x] @@DONE Comprar pan` |
| **Encontrar** | Búsqueda de la etiqueta `@@DONE` en el panel «Navegación» | Sin cambios |

**Panel TODO (`F4`):** este panel muestra siempre las tareas `@@TODO`. Una tarea añadida o completada se actualiza en este panel y en la lista de tareas del panel «Navegación».

- **Doble clic en una tarea:** abre la nota en la línea correcta.
- **Pasar el ratón sobre una tarea:** muestra el nombre de la nota.
- **Clic derecho en una tarea:** propone «✅ Hecho» y «Añadir una tarea @@TODO».
- **Clic derecho en el título o en una zona vacía:** propone «Añadir una tarea @@TODO».
- **Clic en un encabezado de columna:** ordena la lista.
- **Clic en el título:** actualiza el índice.

**Crear una tarea con el teclado:** escriba `@@TODO` seguido del texto en una nota del diario y guárdela (`Ctrl+S`); después, haga clic en el título del panel TODO para actualizar la lista. La casilla `- [ ]` es opcional. Las notas de la carpeta `notes/` no se tienen en cuenta.

**Convertir un texto en tarea (`Ctrl+Shift+T`):** en una nota del diario, seleccione una o varias palabras, haga clic derecho y elija **«Convertir en tarea TODO»** (o `Insertar > Convertir en tarea TODO`). La línea `- [ ] @@TODO texto seleccionado` se añade después de la última tarea de la sección `# TODO` de la nota abierta. El texto original permanece en su sitio.

- Si la selección abarca varias líneas, cada línea no vacía se convierte en una tarea.
- Si la nota no tiene sección TODO, se crea debajo del título que contiene la fecha o, en su defecto, al principio de la nota.
- La nota se guarda de inmediato y la tarea aparece en el panel TODO. Si la nota contiene cambios sin guardar, se le pide confirmación.
- `Ctrl+Z` deshace la adición; guarde después la nota para conservar el cambio.
- La acción solo se aplica a las notas del diario: aparece desactivada para las notas de la carpeta `notes/`, para un documento nuevo que nunca se ha guardado y cuando no hay nada seleccionado.

**Añadir una tarea desde el panel TODO:** haga clic derecho en el título del panel TODO, en una zona vacía de la lista o en una tarea, y elija **«Añadir una tarea @@TODO»**. Escriba el texto de la tarea después de `@@TODO` y acepte. La tarea se añade a la sección `# TODO` de la nota de **hoy**, aunque haya otra nota abierta.

- Si la nota del día no existe, se crea con la plantilla por defecto, sin cambiar la nota mostrada. Si se muestra un documento nuevo aún sin guardar, este se convierte en la nota del día, con la tarea.
- Si la nota del día está abierta con cambios sin guardar, se le pide confirmación, porque se guardará toda la nota.
- `Ctrl+Z` solo deshace la adición si la nota del día está abierta en el editor.

**Completar una tarea:** cuando la lista muestra las tareas `@@TODO`, haga clic derecho en una tarea y elija **«✅ Hecho»**. En la nota, `@@TODO` se sustituye por `@@DONE` y la tarea desaparece de la lista. Si la línea empieza con una casilla, esta se marca: `- [ ] @@TODO Comprar pan` pasa a ser `- [x] @@DONE Comprar pan`.

- Si la línea contiene varias etiquetas `@@TODO`, solo se sustituye la de la tarea elegida. La casilla solo se marca con la última.
- Si la nota está abierta en el editor, se guarda de inmediato. Si contiene cambios sin guardar, se le pide confirmación, porque se guardará toda la nota.
- Si la nota está abierta, `Ctrl+Z` deshace la sustitución; guarde después la nota para conservar el cambio.
- Si la tarea se ha modificado o eliminado mientras tanto, no se cambia nada: un mensaje le avisa y la lista se actualiza.
- Para encontrar las tareas completadas, busque la etiqueta `@@DONE`.


### Búsqueda de texto completo en el diario

Para encontrar una palabra o una expresión en todo el diario, y no solo una etiqueta, use el campo «Buscar en el diario», precedido de una lupa, en el centro de la barra de herramientas. Escriba su texto y pulse **Intro**: se abre la ventana de búsqueda con los resultados.

- **Notas (`.md`, `.markdown`, `.txt`):** se busca en su contenido.
- **Documentos PDF, EPUB y HTML:** se busca solo en el nombre del archivo.
- **Opciones de búsqueda:** de forma predeterminada, se ignoran las mayúsculas y los acentos (`jardin` encuentra «Jardín» y `manana` encuentra «mañana»). Marque **Distinguir mayúsculas y minúsculas** o **Distinguir acentos** para tenerlos en cuenta y vuelva a iniciar la búsqueda.
- **Vista previa:** seleccione una línea para mostrar la nota. La primera coincidencia se resalta en verde y las siguientes en rojo, sea cual sea la palabra buscada.
- **Abrir un resultado:** haga doble clic en una línea o use el botón **Abrir**. Una nota se abre en el editor, en la primera coincidencia; un PDF o un EPUB se abre en el lector; un archivo HTML se abre en una ventana aparte.
- **Mostrar todo:** en la ventana de búsqueda, inicie una búsqueda con el campo vacío o con `*`.


#### Combinar varias palabras

| Texto introducido | Documentos encontrados |
| --- | --- |
| `pan levadura` | Contienen las dos palabras, en cualquier lugar y en cualquier orden (equivale a `pan AND levadura`) |
| `pan OR bollo` | Contienen al menos una de las dos palabras |
| `"pan de masa madre"` | Contienen la expresión exacta |
| `pan -levadura` | Contienen «pan» pero no «levadura» (equivale a `pan NOT levadura`) |
| `pan levadura OR bollo` | Contienen «pan» y «levadura», o bien «bollo» |
| `@@TODO pan` | Contienen la etiqueta y la palabra |


- Los operadores `AND`, `OR` y `NOT` se escriben en inglés y en mayúsculas. También se admiten las formas francesas `ET`, `OU` y `SAUF`, pero no existe una forma española: `Y`, `O` y `NO` se buscan como palabras normales.
- Sin comillas, `pan de masa madre` encuentra los documentos que contienen las cuatro palabras por separado. Ponga entre comillas dobles (`"`) una expresión o un texto Markdown como `"- [ ]"`. Las comillas « » no sirven para esto.
- Una palabra también se encuentra dentro de otra: `arte` encuentra «cartel».


La ventana se cierra al abrir un documento, pero los resultados se conservan: pulse `Ctrl+R` en cualquier momento para volver a mostrarla. Solo se tiene en cuenta el texto guardado: guarde su nota antes de buscar en ella.

## 11. Recorrido por los menús

Esta es una guía visual de todas las funciones accesibles desde la barra de menús.

    Archivo
    ├── Nuevo (Ctrl+N): crea un archivo nuevo, en blanco o a partir de una plantilla.
    ├── Abrir... (Ctrl+O): abre un archivo (Markdown, EPUB, PDF) y lo muestra en el panel adecuado (editor o lector).
    ├── ---
    ├── Guardar en el diario (Ctrl+S): guarda la nota en el directorio del diario. Para un documento nuevo, si la nota del día ya existe, propone añadirlo al final o reemplazarla.
    ├── Guardar como plantilla...: guarda el documento actual como una plantilla nueva reutilizable.
    ├── Guardar como... (Ctrl+Shift+S): guarda la nota actual en un archivo nuevo de su elección.
    ├── ---
    ├── Abrir diario: permite seleccionar una carpeta nueva que servirá de diario.
    ├── Copia de seguridad del diario...: crea un archivo ZIP completo de su diario actual.
    ├── Restaurar diario...: restaura un diario desde un archivo ZIP.
    ├── ---
    ├── Exportar a HTML...: exporta la nota a un archivo HTML.
    ├── Exportar a PDF...: exporta la nota actual a un archivo PDF.
    ├── Exportar diario a EPUB...: crea un libro electrónico en formato EPUB de su diario.
    ├── Exportar diario a PDF...: crea un documento PDF de su diario, con selección de fechas, título y autor.
    ├── ---
    ├── Preferencias...: abre la ventana de personalización de la aplicación.
    ├── ---
    └── Salir (Ctrl+Q): cierra BlueNotebook.

    Edición
    ├── Insertar una plantilla...: inserta el contenido de una plantilla en la posición del cursor.
    ├── ---
    ├── Deshacer (Ctrl+Z): deshace la última acción.
    ├── Rehacer (Ctrl+Y): restablece la última acción deshecha.
    ├── ---
    ├── Buscar (Ctrl+F): busca texto en el editor.
    └── Buscar en el diario... (Ctrl+R): muestra la ventana de búsqueda de texto completo.

    Formato
    ├── Títulos
    │   ├── Nivel 1 (#)
    │   ├── Nivel 2 (##)
    │   ├── Nivel 3 (###)
    │   ├── Nivel 4 (####)
    │   └── Nivel 5 (#####)
    ├── Estilo de texto
    │   ├── Negrita (**texto**) (Ctrl+B)
    │   ├── Cursiva (*texto*)
    │   ├── Tachado (~~texto~~)
    │   └── Resaltado (==texto==)
    ├── Código
    │   ├── Monoespaciado (en línea)
    │   └── Bloque de código
    ├── Listas
    │   ├── • Lista sin ordenar
    │   ├── 1. Lista ordenada
    │   └── ☑️ Lista de tareas
    ├── ---
    └── Restablecer (borrar el formato): elimina todo el formato Markdown de la selección.

    Insertar
    ├── Imagen (Ctrl+Shift+I): inserta una imagen con la sintaxis Markdown `!`. Copia las imágenes en el diario.
    ├── 🔗 Enlace: abre un cuadro de diálogo para crear un enlace a un sitio web o a un archivo local (con copia en el diario si es necesario).
    ├── <> Enlace URL/correo electrónico: encierra entre `< >` la URL o el correo electrónico seleccionado para que se pueda hacer clic en él.
    ├── 📎 Archivo adjunto: inserta un enlace a un archivo adjunto (local o remoto), copiado en el directorio `attachments` del diario.
    ├── 🔖 Marcador: crea un enlace enriquecido a una página web y obtiene automáticamente su título.
    ├── ---
    ├── Línea horizontal: inserta una línea de separación `---`.
    ├── Comentario HTML
    ├── Tabla
    ├── Cita
    ├── ---
    ├── Etiqueta (@@): inserta una etiqueta `@@` o convierte la selección en etiqueta (`proyecto casa` pasa a ser `@@proyecto_casa`).
    ├── Convertir en tarea TODO (Ctrl+Shift+T): añade la selección a la sección TODO de la nota del diario.
    ├── Marca de hora: inserta la hora actual (HH:MM).
    ├── ---
    └── Emoji: abre un submenú para insertar emojis.

    Integraciones
    ├── Cita del día: inserta la cita del día (solo disponible cuando la aplicación está en francés).
    ├── Recorrido GPX: genera un mapa a partir de un archivo GPX.
    ├── Mapa GPS: genera e inserta un mapa estático a partir de coordenadas GPS.
    ├── Vídeo de YouTube: inserta un vídeo o una lista de reproducción de YouTube con su miniatura a partir de una URL.
    ├── Tiempo de Weatherapi.com: inserta las condiciones meteorológicas actuales (temperatura, condiciones, viento, humedad).
    ├── Astronomía del día: inserta los datos astronómicos del día (salida y puesta del sol, fase lunar).
    ├── Libro por ISBN: inserta una ficha completa de un libro (portada, autor, editorial, resumen, etc.) a partir de su ISBN mediante Google Books.
    ├── Álbum de música Discogs: inserta una ficha completa de un álbum de música (portada, sello, lista de pistas, vídeos de YouTube) mediante la API de Discogs, a partir de un código de barras o de un release ID.
    ├── Conversión PDF-Markdown: convierte un archivo PDF en texto Markdown.
    └── Conversión URL(HTML)-Markdown: convierte una página web en texto Markdown.

    Ayuda
    ├── Documentación en línea (Ctrl+H): abre este manual.
    ├── Atajos de teclado: muestra la tabla de atajos de teclado y su definición.
    └── Acerca de: muestra información sobre la aplicación, su versión y su licencia.
  

## 12. Exportación

### 12.1 Exportar a HTML (archivo individual)

Esta función le permite exportar el contenido de la nota Markdown abierta a un archivo HTML estático. Es ideal para compartir rápidamente una nota o consultarla en un navegador web.

- **Acceso:** menú `Archivo > Exportar a HTML...`.
- **Nombre del archivo:** se sugiere un nombre predeterminado, basado en el nombre de su nota y la fecha del día.
- **Memorización:** la aplicación recuerda el último directorio de exportación utilizado para facilitar las próximas exportaciones.
- **Apariencia:** el archivo HTML generado usa el mismo tema visual que la vista previa de la aplicación.


### 12.2 Exportar a PDF (archivo individual)

Exporte la nota Markdown abierta a un documento PDF. Esta opción es útil para archivar una nota concreta o compartirla en un formato universal.

- **Acceso:** menú `Archivo > Exportar a PDF...`.
- **Tecnología:** la exportación se realiza con la biblioteca `WeasyPrint`, que garantiza una representación fiel del contenido.
- **Gestión de las imágenes:** las rutas de las imágenes (incluidas las de la carpeta `images/` del diario o sus subdirectorios) se resuelven correctamente, por lo que aparecen en el PDF.
- **Nombre del archivo:** se sugiere un nombre predeterminado, basado en el nombre de su nota.
- **Memorización:** la aplicación recuerda el último directorio de exportación utilizado.


### 12.3 Exportar el diario a PDF

BlueNotebook le permite crear un documento PDF profesional y paginado de su diario, ideal para archivarlo, imprimirlo o compartirlo. Esta función está disponible en `Archivo > Exportar diario a PDF...`.

Al iniciar esta acción aparece un cuadro de diálogo que le da un control total sobre el contenido de la exportación:

- **Intervalo de fechas:** puede elegir la primera y la última nota para exportar solo un período concreto de su diario. De forma predeterminada, la aplicación propone exportar todas sus notas.
- **Título del diario:** personalice el título que aparecerá en la portada de su PDF. De forma predeterminada se usa «BlueNotebook Journal».
- **Nombre del autor:** puede añadir su nombre en la portada.
- **Imagen de portada:** añada un toque personal seleccionando una imagen (PNG, JPG) que se mostrará en la portada (tamaño máximo 400x400 px).
- **Filtrar por etiqueta:** una lista desplegable le permite seleccionar una de las etiquetas indexadas en su diario. Si elige una etiqueta, solo se exportarán las notas que la contengan (y que estén dentro del intervalo de fechas). Deje «(Ninguna etiqueta)» para exportar todas las notas del período.


**Memorización inteligente:** para ahorrarle tiempo, BlueNotebook recuerda la última carpeta de destino, así como el título y el nombre del autor que haya introducido.

#### Estructura del PDF generado:

1. **Portada:** muestra el título, el nombre del autor, su foto (si la ha elegido) o el logotipo de BlueNotebook y el intervalo de fechas. Si ha filtrado por una etiqueta, también se menciona en esta página.
2. **Notas del diario:** cada nota diaria se añade en una página nueva, respetando el formato de la vista previa HTML.
3. **Paginación:** todas las páginas están numeradas al pie para facilitar la lectura.


Una vez elegidas las opciones, la aplicación genera el archivo PDF en segundo plano. Durante el proceso, el mensaje «Espere...» parpadea en la barra de estado.

### 12.4 Exportar el diario a EPUB

Además del PDF, BlueNotebook le permite convertir su diario en un verdadero libro electrónico en formato EPUB, compatible con los lectores de libros electrónicos (Kobo, Kindle, etc.) y las aplicaciones de lectura. Esta función está disponible en `Archivo > Exportar diario a EPUB...`.

La exportación a EPUB está pensada para ofrecer una experiencia de lectura óptima e incluye numerosas funciones avanzadas:

- **Configuración similar a la del PDF:** puede elegir el intervalo de fechas, el título del libro, el nombre del autor y una imagen de base para la portada.
- **Portada personalizada:** la aplicación genera una portada de libro profesional que combina la imagen elegida con el título, el autor y el intervalo de fechas sobre un fondo elegante.
- **Índice:** se crea automáticamente un índice con enlaces, con una entrada por cada nota diaria, para que pueda navegar fácilmente por su libro.
- **Integración de las imágenes:** todas las imágenes de sus notas (locales o web) se descargan, redimensionan, comprimen e integran automáticamente en el archivo EPUB. Así, su libro es 100 % autónomo.
- **Índice de etiquetas:** para una navegación temática, al final del libro se genera un índice de todas sus etiquetas (`@@etiqueta`). Cada etiqueta va seguida de una lista de enlaces que llevan directamente a cada una de sus apariciones en el diario.


El resultado es un archivo `.epub` de gran calidad, listo para transferirlo a su lector y releer cómodamente sus recuerdos.

**Nota:** para usar esta función deben estar instaladas las bibliotecas de Python `EbookLib`, `Pillow`, `BeautifulSoup4`, `requests` y `cairosvg`.

## 13. Copia de seguridad y restauración del diario

BlueNotebook dispone de un sistema completo de copia de seguridad y restauración de su diario, con funciones avanzadas de fusión inteligente y de seguridad.

### Copia de seguridad del diario

#### Cómo crear una copia de seguridad

1. **Abrir el menú:** `Archivo > Copia de seguridad del diario...`
2. **Elegir la ubicación:** de forma predeterminada, BlueNotebook propone el último directorio utilizado. El nombre del archivo se genera automáticamente: `BlueNotebook-Backup-2026-01-24-15-30.zip`. Puede cambiar el nombre y la ubicación según sus necesidades.
3. **Iniciar la copia:** valide la ubicación. El mensaje *«Copia de seguridad en curso...»* parpadea en la barra de estado. Puede seguir usando la interfaz durante la copia. Al final aparece un mensaje de confirmación con la ruta completa.


#### Contenido de la copia de seguridad

El archivo ZIP contiene:

- Todos sus archivos `.md` (notas diarias)
- La carpeta `notes/` (notas adicionales)
- La carpeta `images/` (imágenes insertadas)
- La carpeta `attachments/` (archivos adjuntos)
- La carpeta `gpx/` (recorridos GPS)
- Los archivos de índice (etiquetas, etc.)


**Exclusiones automáticas:** directorios `__pycache__` (caché de Python)

### Restauración del diario

#### Cómo restaurar un diario

1. **Abrir el menú:** `Archivo > Restaurar diario...`

2. **Seleccionar la copia:** elija el archivo `.zip` que desea restaurar. De forma predeterminada, el cuadro de diálogo se abre en el último directorio de copias de seguridad utilizado.

3. **Elegir la estrategia de restauración:** un cuadro de diálogo muestra dos opciones:
  - **Opción 1: Fusión inteligente (recomendado)**         **Comportamiento:**

    - Los **archivos nuevos** de la copia se **añaden** al diario actual
    - Los **archivos existentes** se **conservan**
    - En caso de **conflicto** (mismo nombre de archivo): su archivo actual se **conserva** y el archivo de la copia se **renombra** con la extensión `.restored`

        **Ventajas:** no se pierde ningún dato, puede comparar las versiones en conflicto y fusionarlas manualmente.

  - **Opción 2: Reemplazo completo**         **Comportamiento:** el contenido **actual** del diario se **elimina por completo** y el contenido de la **copia** lo **reemplaza íntegramente**.

        **Atención:** se eliminarán todos sus datos actuales (se creará automáticamente una copia de seguridad previa).

        **Use esta opción:** para restaurar una copia completa, para migrar a un diario nuevo o cuando esté seguro de querer reemplazar todo el contenido.

4. **Seguir el progreso:** un cuadro de diálogo muestra el progreso en 5 fases:
  1. Validación del archivo comprimido (0-10 %): comprobación de la integridad del ZIP
  2. Copia de seguridad del diario actual (10-30 %): creación de la copia de seguridad previa
  3. Extracción del archivo comprimido (30-70 %): descompresión de los archivos
  4. Fusión inteligente o reemplazo completo (70-95 %)
  5. Finalización (95-100 %): limpieza y comprobación

    El mensaje *«Restauración en curso...»* parpadea en la barra de estado. La interfaz sigue respondiendo.

5. **Resultado:** al final de la restauración, un mensaje de resumen indica el número de archivos añadidos, de conflictos resueltos y de archivos conservados, así como la ruta de la copia de seguridad previa.

6. **Reinicio necesario:** la aplicación se cierra automáticamente después de la restauración. **Vuelva a iniciar BlueNotebook** para usar el diario restaurado.

### Copia de seguridad previa automática

Antes de **cualquier** restauración (fusión o reemplazo), BlueNotebook crea automáticamente una copia de su diario actual.

**Formato del nombre:** `{journal_directory}.bak-YYYYMMDD-HHMMSS`

**Ejemplo:** `/home/user/BlueNotebookJournal.bak-20260124-153045`

**¿Dónde está la copia?** En el mismo directorio que contiene su diario actual, con el nombre del diario seguido de la fecha y la hora.

**¿Por qué es importante?** En caso de error, o si restaura la copia equivocada, su diario actual queda intacto en esta copia. Para recuperarlo, basta con copiar el contenido de `.bak-*` a su diario.

**Nota:** estas copias **no se eliminan automáticamente**. Recuerde borrarlas manualmente de vez en cuando.

### Validación del archivo ZIP

Antes de cualquier restauración, BlueNotebook valida el archivo ZIP:

- **Integridad del ZIP:** comprueba que ni el archivo ni ninguno de los elementos que contiene están dañados
- **Estructura del diario:** presencia de archivos `.md` (notas) y detección de los directorios estándar
- **Seguridad:** ausencia de rutas peligrosas (enlaces simbólicos, `..`, rutas absolutas)


**Resultados posibles:**

- **Archivo válido:** la restauración puede continuar
- **Archivo sospechoso:** aparece una advertencia, pero puede continuar
- **Archivo dañado:** la restauración se bloquea con un mensaje de error


## 14. Personalización (Preferencias)

La ventana Preferencias, disponible en `Archivo > Preferencias...`, es el centro de control para adaptar BlueNotebook a sus gustos. Los cambios se aplican al hacer clic en «Aceptar».

### Pestaña «General»

- **Idioma de la aplicación:** permite elegir entre francés, inglés y español. Es necesario reiniciar la aplicación.
- **Fuente de la aplicación:** permite elegir la fuente y el tamaño que se aplicarán a toda la interfaz (menús, botones, paneles, etc.). Es ideal para mejorar la legibilidad o adaptar la aplicación a sus preferencias. Es necesario reiniciar la aplicación para que el cambio se aplique en todas partes.
- **Mostrar las estadísticas de indexación (palabras y etiquetas) en la barra de estado:** marque esta casilla para mostrarlas de forma permanente.
- **Etiquetas excluidas de la nube:** permite ocultar algunas etiquetas de la nube sin quitarlas del índice de búsqueda.


### Pestaña «Visualización»

Esta pestaña es el centro de la personalización visual. Está dividida a su vez en tres pestañas: «Editor Markdown», «Vista previa HTML» y «Exportación a PDF».

#### 14.1 Temas del editor

En la pestaña **«Editor Markdown»** puede cambiar todos los aspectos de la zona de escritura, tanto si desea usar un tema ya preparado como crear el suyo.

**¿Mostrar los números de línea?**

Marque esta casilla para mostrar un margen con los números de línea a la izquierda del editor. Es práctico para orientarse en documentos largos.

**Temas del editor (claros y oscuros)**

Para empezar rápidamente, BlueNotebook incluye temas propios y otros inspirados en el excelente editor Markdown [Ghostwriter](https://ghostwriter.kde.org/es/).

- **Seleccionar un tema:** haga clic en este botón para elegir un tema ya preparado (como «Classic Light» o «Classic Dark»). Los colores de la ventana de preferencias se actualizan al instante para que pueda ver el resultado.


**Personalización avanzada y creación de temas**

Si desea ir más allá, puede ajustar cada color por separado (fondo, texto, títulos, código, etc.) e incluso la fuente.

- **Guardar como tema:** cuando haya creado una paleta de colores que le guste, haga clic en este botón para guardarla como un tema nuevo. Estará disponible en la lista de selección.


#### 14.2 Temas de la vista previa HTML

En la pestaña **«Vista previa HTML»** puede cambiar por completo la apariencia del panel de vista previa, lo que también afecta a sus **exportaciones a HTML**.

La apariencia se controla mediante hojas de estilo CSS. Para ayudarle a elegir, la ventana de preferencias incluye una muestra del resultado.

- **Seleccionar un tema CSS:** haga clic en este botón para elegir uno de los estilos propuestos. Encontrará temas claros y oscuros inspirados en la apariencia de GitHub.
- **Muestra instantánea:** en cuanto selecciona un tema de la lista, una pequeña ventana de muestra se actualiza para enseñarle el aspecto de los títulos, párrafos, enlaces y bloques de código. Así puede juzgar la apariencia antes de validar su elección.


El tema que valide se guarda y se aplicará automáticamente en cada inicio de BlueNotebook.

#### 14.3 Temas de la exportación a PDF

Del mismo modo, puede elegir un tema CSS **específico para sus exportaciones a PDF**. Es muy útil para usar un tema oscuro al escribir en pantalla y un tema claro, optimizado para la impresión, en sus documentos PDF.

- **Acceso:** vaya a `Archivo > Preferencias... > Visualización > Exportación a PDF`.
- **Seleccionar un tema CSS para el PDF:** haga clic en este botón para elegir un estilo de la carpeta `resources/css_pdf/`. Estos temas están pensados especialmente para la maquetación de documentos PDF.
- **Muestra instantánea:** como en la vista previa HTML, una pequeña ventana le enseña el aspecto del tema seleccionado antes de validar su elección.


Esta separación le ofrece la máxima flexibilidad para que sus documentos finales tengan exactamente la apariencia que desea, sea cual sea su tema de trabajo diario.

El botón **«Valores de visualización predeterminados»**, en la pestaña «Visualización», restablece todas las opciones de esta pestaña (colores del editor, tema de la vista previa, etc.) a sus valores de origen.

### Pestaña «Paneles»

Controle qué paneles se muestran de forma predeterminada al iniciar la aplicación para tener un espacio de trabajo a su medida:

- **Mostrar el panel 'TODO' (`F4`)**: marcado de forma predeterminada
- **Mostrar el panel 'Notas' (`F9`)**
- **Mostrar el panel de navegación (`F6`)**
- **Mostrar el panel 'Esquema del documento' (`F7`)**
- **Mostrar el panel del editor**
- **Mostrar el panel 'Vista previa HTML' (`F5`)**
- **Mostrar el panel 'Lector' (`F8`)**

El editor siempre está visible. Las casillas marcadas se aplican al validar las preferencias y después en cada inicio. Abrir o cerrar un panel con su botón o su atajo no modifica estas opciones.


### Pestaña «Integraciones»

Gestione las funciones adicionales: cita del día, vídeos de YouTube y sus transcripciones, el tiempo, astronomía y Discogs. Cada una se describe en la [sección 9](#integrations).

### El archivo `settings.json`

Todos los cambios que hace en la ventana Preferencias se guardan en un archivo de texto llamado `settings.json`. Este archivo contiene su configuración personal.

#### ¿Para qué sirve?

Conserva todas sus opciones de personalización:

- Las fuentes y los colores del editor.
- La visibilidad predeterminada de los paneles.
- Las etiquetas que desea excluir de la nube.
- Las opciones de integración, como los vídeos de YouTube.


Gracias a este archivo, BlueNotebook recuerda sus preferencias cada vez que lo inicia. Incluso puede hacer una copia de él para trasladar su configuración a otro ordenador.

#### ¿Dónde se encuentra?

La ubicación depende de su sistema operativo:

- **En Linux:** `~/.config/BlueNotebook/settings.json` (donde `~` es su carpeta personal).
- **En Windows:** `C:\Users\SuNombre\.config\BlueNotebook\settings.json`


**Atención:** no se recomienda modificar este archivo manualmente, salvo que sepa lo que hace. Un error de sintaxis podría restablecer sus preferencias. Use siempre la ventana Preferencias para cambiar los ajustes de forma segura.

## 15. Atajos de teclado

| Acción | Atajo |
| --- | --- |
| Nuevo | `Ctrl+N` |
| Abrir... | `Ctrl+O` |
| Guardar en el diario | `Ctrl+S` |
| Guardar como... | `Ctrl+Shift+S` |
| Salir | `Ctrl+Q` |
| Deshacer | `Ctrl+Z` |
| Rehacer | `Ctrl+Y` |
| Buscar | `Ctrl+F` |
| Buscar en el diario... | `Ctrl+R` |
| Negrita | `Ctrl+B` |
| Insertar una imagen | `Ctrl+Shift+I` |
| Convertir la selección en tarea TODO | `Ctrl+Shift+T` |
| Mostrar/Ocultar los detalles de las notas | `Ctrl+M` |
| Abrir la ayuda en línea | `Ctrl+H` |
| Mostrar/Ocultar panel TODO | `F4` |
| Mostrar/Ocultar vista previa HTML | `F5` |
| Mostrar/Ocultar navegación del diario | `F6` |
| Mostrar/Ocultar esquema del documento | `F7` |
| Mostrar/Ocultar lector | `F8` |
| Mostrar/Ocultar explorador de notas | `F9` |

`Ctrl+H` abre la ayuda desde cualquier ventana de BlueNotebook, incluidos los cuadros de diálogo. El menú `Ayuda > Atajos de teclado` muestra la lista de atajos en la aplicación.


## 16. Preguntas frecuentes (FAQ)

Aquí encontrará las respuestas a las preguntas más frecuentes sobre el uso de la aplicación.

### Gestión del diario y de las notas

P: ¿Cómo creo una nota nueva para el día?
**R:** ¡Es automático! Al iniciarse, BlueNotebook abre la nota correspondiente a la fecha del día (ej.: `20250927.md`) o le presenta una página nueva. Solo tiene que empezar a escribir.

P: ¿Cómo añado información a la nota del día si ya existe?
**R:** Abra la nota del día con el botón **📅 Hoy**, escriba a continuación del texto existente y guarde (`Ctrl+S`). Recuerde que, al guardar, el contenido del editor reemplaza por completo el del archivo.

P: ¿Cómo puedo consultar o modificar la nota de otro día?
**R:** Tiene dos opciones principales:

1. **Use el calendario** del panel «Navegación». Los días con una nota aparecen destacados. Haga clic en una fecha para abrir la nota correspondiente.
2. Use el menú `Archivo > Abrir...` (`Ctrl+O`) para buscar manualmente en la carpeta de su diario.

### El editor Markdown

P: ¿Qué es Markdown?
**R:** Markdown es una sintaxis muy sencilla para dar formato al texto. En lugar de hacer clic en botones, usa símbolos para indicar el formato, sin apartar las manos del teclado. La vista previa le muestra el resultado en tiempo real.

P: ¿Cómo pongo texto en negrita o en cursiva?
**R:** Para la **negrita**, rodee el texto con dos asteriscos: `**texto en negrita**`. Para la *cursiva*, rodéelo con un solo asterisco: `*texto en cursiva*`. También puede usar el menú `Formato > Estilo de texto`.

P: ¿Hay una forma rápida de dar formato al texto sin usar los menús?
**R:** ¡Sí! Además de los atajos de teclado, puede hacer **clic derecho** en el texto seleccionado. Aparecerá un menú contextual con acceso directo a las opciones de formato, incluidos los submenús **Títulos**, **Listas**, **Estilo de texto** y **Código**.

P: ¿Qué diferencia hay entre «🔗 Enlace» y «<> Enlace URL/correo electrónico»?
**R:**

- **🔗 Enlace**: abre un cuadro de diálogo para crear un enlace con un texto personalizado (ej.: `Visite nuestro sitio`). Si no ha seleccionado nada, los campos están vacíos. Si ha seleccionado un texto, se usa como texto del enlace.
- **<> Enlace URL/correo electrónico**: es una acción rápida. Seleccione una URL o una dirección de correo electrónico en su texto y esta acción la encerrará entre los signos `< >` (`<https://example.com>`) para que se pueda hacer clic en ella en la vista previa.

P: ¿Cómo limpio un párrafo con mal formato (por ejemplo, después de convertir un PDF)?
**R:** Seleccione el párrafo que contiene saltos de línea o espacios superfluos, haga clic derecho y elija `Formato > Limpiar el párrafo`. La aplicación unirá las líneas en un solo párrafo fluido y eliminará los espacios sobrantes.

### Búsqueda y navegación

P: ¿Cómo encuentro rápidamente una información en mi diario?
**R:** Para buscar una palabra o una expresión, use el campo «Buscar en el diario» de la barra de herramientas. Para buscar una etiqueta, use el campo de búsqueda del panel «Navegación», debajo del calendario.

P: ¿Cómo busco una etiqueta concreta (ej.: `@@proyecto`)?
**R:** Escriba `@@proyecto` en el campo de búsqueda del panel «Navegación» y pulse `Intro`. La búsqueda no distingue mayúsculas. Las etiquetas se indexan en mayúsculas y sin acentos (`@@jardín` aparece como `@@JARDIN`), así que escriba su búsqueda sin acentos: `@@jardin`. También puede hacer clic en el botón `▼` para ver la lista de todas sus etiquetas.

P: ¿Para qué sirve la «Nube de etiquetas»?
**R:** Le muestra las etiquetas que usa con más frecuencia. Es una forma de ver los temas principales de su diario. **¡Haga clic en una etiqueta de la nube para buscarla de inmediato!**

P: ¿Cómo añado una tarea sin salir de la nota que estoy leyendo?
**R:** Muestre el panel TODO (`F4`), haga clic derecho en su título y elija «Añadir una tarea @@TODO». La tarea se añade a la nota de hoy.

P: ¿Qué ocurre cuando hago doble clic en un resultado de búsqueda?
**R:** La aplicación abre la nota correspondiente y coloca el cursor **directamente en la línea** donde se ha encontrado la coincidencia. Es una forma rapidísima de recuperar el contexto exacto de una información.

### Copia de seguridad y protección

P: ¿Cómo hago una copia de seguridad completa de todo mi diario?
**R:** Vaya a `Archivo > Copia de seguridad del diario...`. Se creará un archivo `.zip` con todas sus notas y los archivos de índice. Es una buena costumbre hacerlo con regularidad.

P: ¿Cómo restauro mi diario desde una copia de seguridad?
**R:** Use `Archivo > Restaurar diario...`. El procedimiento es muy seguro: antes de restaurar, BlueNotebook hace una copia de su diario actual (ej.: `MiDiario.bak-20250927-103000`). **Así siempre podrá recuperar sus datos actuales.** Solo tendrá que reiniciar la aplicación después de la restauración.

### Exportar y compartir

P: ¿Cómo puedo compartir una de mis notas?
**R:** La mejor forma de compartir una nota es exportarla a HTML. Vaya a `Archivo > Exportar a HTML...`. Se abrirá un cuadro de diálogo que propone un nombre de archivo (`BlueNotebook-nombre-fecha.html`) y recuerda la última carpeta utilizada. El archivo HTML generado usa el mismo tema visual que la vista previa de la aplicación.

P: ¿Cómo puedo crear un PDF de todo mi diario o de una parte?
**R:** Use la función `Archivo > Exportar diario a PDF...`. Es una herramienta potente que le permite crear un documento PDF profesional. En el cuadro de diálogo podrá:

- Seleccionar un **intervalo de fechas** para incluir solo algunas notas.
- Definir un **título**, un **nombre de autor** e incluso una **imagen de portada**.
La aplicación recuerda sus elecciones (carpeta, título, autor) para ahorrarle tiempo en las próximas exportaciones. El resultado es un documento paginado, perfecto para archivarlo o imprimirlo.

P: ¿Cómo convierto mi diario en un libro electrónico (EPUB)?
**R:** Use `Archivo > Exportar diario a EPUB...`. Esta función convierte su diario en un verdadero libro electrónico. Además de las opciones de fechas, título y autor, la exportación a EPUB incluye:

- Una **portada personalizada** generada automáticamente.
- Un **índice** con enlaces.
- La **integración de todas sus imágenes**, redimensionadas y comprimidas.
- Un **índice de etiquetas** al final del libro para navegar por temas.
Es la solución ideal para releer cómodamente sus recuerdos en cualquier lector de libros electrónicos.

### Personalización y temas

P: ¿Cómo puedo crear mi propio tema de colores para el editor Markdown?
**R:** ¡Es muy sencillo!

1. Vaya a `Archivo > Preferencias... > Visualización > Editor Markdown`.
2. Ajuste los distintos colores (fondo, texto, títulos, etc.) y la fuente hasta obtener un resultado que le guste.
3. Haga clic en el botón `Guardar como tema`.
4. Dé un nombre a su tema (ej.: «Mi tema oscuro») y valide.
Su tema queda guardado y puede seleccionarlo en cualquier momento con el botón `Seleccionar un tema`.

P: ¿Cómo modifico un tema existente?
**R:**

1. Vaya a `Archivo > Preferencias... > Visualización > Editor Markdown`.
2. Haga clic en `Seleccionar un tema` y elija el tema que desea modificar. Sus colores se cargan en la interfaz.
3. Cambie los colores o la fuente que desee ajustar.
4. Haga clic en `Guardar como tema`. Puede darle un nombre nuevo para crear una variante, o usar el mismo nombre para sobrescribir y actualizar el tema existente.

## 17. Principales paquetes de Python

Esta es una lista de las principales bibliotecas de Python en las que se basa BlueNotebook, con una explicación de su función.

### Interfaz gráfica y componentes básicos

- **PyQt5**: es el corazón de la aplicación. Este framework se usa para crear toda la interfaz de usuario: ventanas, botones, menús y paneles. La parte `QWebEngineWidgets` se usa específicamente para la vista previa HTML en tiempo real.   - **Autor:** Riverbank Computing
  - **Sitio oficial:** [www.riverbankcomputing.com](https://www.riverbankcomputing.com)


### Procesamiento de Markdown y HTML

- **python-markdown**: esta biblioteca es esencial para convertir el texto que escribe en Markdown al formato HTML que se muestra en el panel de vista previa.   - **Autor:** Waylan Limberg y colaboradores
  - **Repositorio de GitHub:** [github.com/Python-Markdown/markdown](https://github.com/Python-Markdown/markdown)
- **Pygments**: la usa `python-markdown` para el resaltado de sintaxis de los bloques de código en la vista previa HTML, lo que hace el código mucho más legible.   - **Autor:** Georg Brandl y colaboradores
  - **Repositorio de GitHub:** [github.com/pygments/pygments](https://github.com/pygments/pygments)
- **pymdown-extensions**: aporta funciones de Markdown que no están en la versión básica, como el resaltado (`==texto==`) o el texto tachado (`~~texto~~`).   - **Autor:** Isaac Muse
  - **Repositorio de GitHub:** [github.com/facelessuser/pymdown-extensions](https://github.com/facelessuser/pymdown-extensions)
- **BeautifulSoup4 (`bs4`)**: una herramienta muy potente que se usa en varios lugares para analizar código HTML. Sirve, por ejemplo, para extraer la cita del día y para encontrar y procesar las imágenes y las etiquetas al exportar a EPUB.   - **Autor:** Leonard Richardson
  - **Sitio oficial:** [www.crummy.com/software/BeautifulSoup/](https://www.crummy.com/software/BeautifulSoup/)


### Exportación de documentos

- **WeasyPrint**: es la biblioteca que genera las exportaciones a PDF de gran calidad. Toma el contenido HTML del diario y lo transforma en un documento PDF paginado.   - **Autor:** Kozea
  - **Repositorio de GitHub:** [github.com/Kozea/WeasyPrint](https://github.com/Kozea/WeasyPrint)
- **EbookLib**: la biblioteca central para crear archivos en formato EPUB. Se encarga de ensamblar los capítulos, crear el índice e integrar la portada y las imágenes.   - **Autor:** Aleksandar Erkalovic
  - **Repositorio de GitHub:** [github.com/aerkalov/ebooklib](https://github.com/aerkalov/ebooklib)


### Gestión de los PDF

- **PyMuPDF (`fitz`)**: una biblioteca muy rápida y versátil para leer, representar y extraer datos de archivos PDF. Es la base del lector de PDF: gestiona la visualización de las páginas, la extracción del índice y la selección de texto.   - **Repositorio de GitHub:** [github.com/pymupdf/PyMuPDF](https://github.com/pymupdf/PyMuPDF)


### Conversión de documentos

- **pymupdf4llm**: una biblioteca del ecosistema PyMuPDF que se usa para convertir PDF a Markdown. Está optimizada para extraer un contenido limpio y estructurado, adecuado para los grandes modelos de lenguaje (LLM).   - **Repositorio de GitHub:** [github.com/pymupdf/pymupdf-llm](https://github.com/pymupdf/pymupdf-llm)


### Tratamiento de imágenes

- **Pillow** (un fork de PIL): se usa para todo lo relacionado con el tratamiento de imágenes. Sirve sobre todo para crear la imagen de portada de la exportación a EPUB (combinando una imagen y texto) y para redimensionar y comprimir las imágenes antes de incluirlas en el libro electrónico.   - **Autor:** Alex Clark y colaboradores
  - **Repositorio de GitHub:** [github.com/python-pillow/Pillow](https://github.com/python-pillow/Pillow)
- **cairosvg**: una biblioteca especializada que convierte las imágenes vectoriales SVG a formato PNG, ya que Pillow no puede leer los SVG de forma nativa. Es fundamental para la exportación a EPUB.   - **Autor:** Kozea
  - **Repositorio de GitHub:** [github.com/Kozea/cairosvg](https://github.com/Kozea/cairosvg)


### Integraciones y red

- **requests**: es la biblioteca de referencia para hacer peticiones por Internet. Se usa para obtener la cita del día, la información de los vídeos de YouTube y los datos del tiempo, y para descargar las imágenes desde sus URL al exportar a EPUB.   - **Autor:** Python Software Foundation (responsable actual)
  - **Repositorio de GitHub:** [github.com/psf/requests](https://github.com/psf/requests)
- **geopy**: se usa para la geolocalización, sobre todo para convertir los nombres de ciudades en coordenadas geográficas (latitud y longitud) para la integración «Astronomía del día».   - **Autor:** Geopy Contributors
  - **Repositorio de GitHub:** [github.com/geopy/geopy](https://github.com/geopy/geopy)

---


*Este manual se ha redactado para la versión V5.2.1 de BlueNotebook.*

Si encuentra errores o fallos, puede notificarlos en el [sitio del desarrollador](https://github.com/lephotographelibre/BlueNotebook/issues).

BlueNotebook es un software libre distribuido bajo los términos de la [Licencia Pública General de GNU v3](https://www.gnu.org/licenses/gpl-3.0.html).
