# PYBOT ACADEMY

Ingeniería de prompts con ChatGPT, de principiante a avanzado. Curso en español con 9 capítulos y 3 anexos. La plataforma no utiliza API, claves ni contraseñas de ChatGPT. Cada alumno abre su propia sesión en una ventana independiente o pestaña y transfiere prompts y respuestas manualmente.

## Despliegue
1. Descomprime el ZIP y sube su contenido a la raíz de un repositorio GitHub (por ejemplo, `pybot-academy`). Incluye `.streamlit/config.toml`.
2. En https://share.streamlit.io/ selecciona el repositorio y la rama `main` (o la rama que uses).
3. Selecciona `app.py` como archivo principal y pulsa Deploy. No se requieren secrets.

Prueba local (Python 3.11 recomendado):

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Programa

| Módulo | Tema |
|---|---|
| 01 | Estructura básica |
| 02 | Claridad y precisión |
| 03 | Roles |
| 04 | Datos e instrucciones |
| 05 | Formato de salida |
| 06 | Tareas por etapas |
| 07 | Few-shot |
| 08 | Alucinaciones |
| 09 | Prompts complejos |
| A1 | Encadenamiento |
| A2 | Herramientas y llamadas a funciones (simulación manual) |
| A3 | Búsqueda y recuperación |

Cada módulo tiene un Excel descargable con teoría, laboratorio, evaluación de tres preguntas y soluciones. Los alumnos pueden descargar otra copia con sus propias evidencias. La sesión no tiene almacenamiento permanente.

## Archivos
- `app.py`: interfaz Streamlit.
- `course.py`: contenidos y actividades de los 12 módulos.
- `data/`: 12 archivos XLSX ya construidos.
- `requirements.txt`: dependencias de ejecución.
- `assets/`: identidad visual.
- `.streamlit/config.toml`: tema.
- `GUIA_DESPLIEGUE.md`: pasos de publicación.
- `build_workbooks.py`: script opcional de generación, requiere artifact_tool (no necesario para ejecutar la app ni desplegar).

## Fuente y alcance
Adaptación didáctica de los temas y ejercicios de *Anthropic's Prompt Engineering Interactive Tutorial [Answer Key]*, suministrado por el usuario. No es una traducción íntegra de sus 25 hojas. Se han adaptado las prácticas de Claude for Sheets al ChatGPT de uso personal y creado ejemplos complementarios, evaluaciones y datos ficticios identificados. Los anexos de herramientas y recuperación son ampliaciones didácticas de las notas introductorias originales. No es un curso oficial de OpenAI ni de Anthropic. Revisa las condiciones de reutilización del original antes de distribuir material públicamente.

El botón abre ChatGPT en una ventana independiente o pestaña; no incrusta su interfaz ni transmite automáticamente información. El plan y los límites del chat dependen de la cuenta de cada estudiante. No se factura API a la academia.

## Laboratorio de práctica libre con ChatGPT

En cada uno de los 12 módulos, elige una actividad y abre ChatGPT en una ventana independiente. Hay un solo botón de acceso; si el navegador bloquea la apertura, permite las ventanas emergentes. Según el navegador, la ventana puede abrirse como pestaña. El componente HTML solo contiene el botón: no incrusta ChatGPT ni lee su sesión. Coloca ambas ventanas lado a lado usando las funciones de tu sistema operativo.

Copia cualquier prompt de la clase y pégalo en ChatGPT, o escribe tu propio prompt directamente en su cuadro de mensajes. No es obligatorio usar los editores de Streamlit. Para guardar evidencias, puedes seguir estos pasos opcionales:

1. Edita o registra la versión inicial y prueba en ChatGPT.
2. Pega la respuesta en el campo de la versión 1.
3. Crea una versión mejorada, pruébala y pega la nueva respuesta.
4. Escribe una reflexión y descarga las evidencias. La copia exportada incluye la hoja `05 Comparación`; los 12 Excel base no se modifican.

Los borradores se conservan al cambiar de actividad o módulo durante la misma sesión de Streamlit. No existe persistencia después de cerrar o recargar la sesión. Los contenidos de los campos pueden pasar por el servidor de Streamlit; evita introducir datos sensibles. No existe integración automática ni facturación de API.
