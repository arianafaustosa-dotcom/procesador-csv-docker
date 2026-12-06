
# Procesador de CSV con Docker

## Descripción

Este proyecto permite automatizar la limpieza y el procesamiento de archivos CSV mediante Python y Pandas, utilizando Docker para garantizar la portabilidad de la aplicación.

El programa elimina registros duplicados y valores faltantes, genera un archivo CSV limpio y calcula estadísticas descriptivas de las columnas numéricas.

## Tecnologías utilizadas

- Python 3.12.8
- Pandas 2.2.3
- NumPy 1.26.4
- Docker
- Git y GitHub

## Estructura del proyecto

- main.py: script de procesamiento.
- requirements.txt: dependencias con versiones fijas.
- Dockerfile: configuración de la imagen.
- .dockerignore: exclusión de archivos innecesarios.
- .gitignore: exclusión de archivos locales.
- input/: datos ficticios de entrada.
- output/: resultados generados.
- evidencias/: capturas de las pruebas realizadas.

## Requisitos

- Docker instalado y en ejecución.
- Descargar o clonar este repositorio.
- Abrir una terminal en la carpeta del proyecto.

No es necesario instalar Python ni Pandas en el equipo.

## Construcción de la imagen

```bash
docker build -t procesador-csv:1.0.0 .
```

## Variables de entorno

| Variable | Valor predeterminado | Descripción |
|---|---|---|
| INPUT_FILE | /app/input/datos.csv | Archivo CSV de entrada |
| OUTPUT_DIR | /app/output | Directorio de resultados |

## Volúmenes

| Carpeta local | Ruta del contenedor | Permisos |
|---|---|---|
| input | /app/input | Solo lectura |
| output | /app/output | Lectura y escritura |

La aplicación no requiere puertos porque realiza un procesamiento de datos sin utilizar un servidor web.

## Ejecución en Windows (PowerShell)

Crear la carpeta de salida:

```powershell
New-Item -ItemType Directory -Force output
```

Ejecutar el contenedor:

```powershell
docker run --rm -v "${PWD}/input:/app/input:ro" -v "${PWD}/output:/app/output" -e INPUT_FILE=/app/input/datos.csv -e OUTPUT_DIR=/app/output procesador-csv:1.0.0
```

## Imagen publicada en Docker Hub

La imagen está disponible públicamente en:

https://hub.docker.com/r/arianan005/procesador-csv

Versión: 1.0.0

Descargar la imagen:

```bash
docker pull arianan005/procesador-csv:1.0.0
```

Ejecutar directamente desde la imagen publicada en Windows:

```powershell
docker run --rm -v "${PWD}/input:/app/input:ro" -v "${PWD}/output:/app/output" -e INPUT_FILE=/app/input/datos.csv -e OUTPUT_DIR=/app/output arianan005/procesador-csv:1.0.0
```

Para Linux o macOS, crear primero la carpeta de salida:

```bash
mkdir -p output
```

Ejecutar:

```bash
docker run --rm -v "$(pwd)/input:/app/input:ro" -v "$(pwd)/output:/app/output" -e INPUT_FILE=/app/input/datos.csv -e OUTPUT_DIR=/app/output arianan005/procesador-csv:1.0.0
```

En Linux, el usuario del contenedor debe tener permisos de escritura sobre la carpeta de salida.

## Resultado esperado

```text
Procesamiento completado correctamente
Registros originales: 12
Registros finales: 9
Registros eliminados: 3
Resultados guardados en: /app/output
```

Archivos generados:

- datos_limpios.csv
- estadisticas.csv

## Buenas prácticas aplicadas

- Imagen base slim con versión fija.
- Dependencias con versiones específicas.
- Aprovechamiento de la caché de capas.
- Usuario sin privilegios de administrador.
- CMD en formato exec.
- Configuración mediante variables de entorno.
- Persistencia de resultados mediante volúmenes.
- Protección de los datos originales mediante solo lectura.
- Exclusión de archivos innecesarios mediante .dockerignore.

## Prueba de aceptación

Se eliminaron las etiquetas locales de la imagen, se verificó su ausencia mediante docker images y posteriormente se descargó la versión 1.0.0 desde Docker Hub.

La ejecución fue exitosa y produjo los mismos resultados que la prueba inicial, demostrando que no es necesario reconstruir la imagen para utilizar la aplicación.

## Evidencias

Las capturas de construcción, publicación y ejecución se encuentran en la carpeta evidencias.

## Conclusión

El proyecto demuestra cómo Docker facilita la distribución y ejecución de aplicaciones de procesamiento de datos. La configuración externa y el uso de volúmenes permiten reutilizar el programa sin modificar su código fuente, mientras que las buenas prácticas de construcción favorecen la seguridad y reproducibilidad.
