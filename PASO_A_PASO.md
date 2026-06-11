# Guía paso a paso — Configurar y usar `convert_audio.py` en un computador nuevo

Esta guía cubre todo lo necesario para que cualquier usuario pueda correr el script desde cero, sin conocimiento previo del repositorio.

---

## Paso 1 — Verificar que Python 3.9+ está instalado

Abre una terminal y ejecuta:

```bash
python3 --version
```

- Si ves algo como `Python 3.9.x` o superior, puedes continuar.
- Si el comando no se encuentra o la versión es inferior a 3.9, descarga e instala Python desde [python.org/downloads](https://www.python.org/downloads/).

> **Windows:** durante la instalación, marca la opción **"Add Python to PATH"** antes de confirmar.

---

## Paso 2 — Instalar ffmpeg

`ffmpeg` es la herramienta que hace la conversión real del audio. Sin ella el script no funciona.

**macOS (con Homebrew):**
```bash
brew install ffmpeg
```
Si no tienes Homebrew, instálalo primero desde [brew.sh](https://brew.sh).

**Ubuntu / Debian:**
```bash
sudo apt update && sudo apt install ffmpeg
```

**Windows:**
1. Descarga el ejecutable desde [ffmpeg.org/download.html](https://ffmpeg.org/download.html).
2. Descomprime el archivo y copia la ruta de la carpeta `bin/`.
3. Agrégala a la variable de entorno `PATH` del sistema.

**Verifica que quedó bien instalado:**
```bash
ffmpeg -version
```
Debes ver la versión de ffmpeg impresa en pantalla. Si da error, revisa que el PATH esté correcto.

---

## Paso 3 — Clonar el repositorio

Elige la carpeta donde quieres guardar el proyecto y ejecuta:

```bash
git clone https://github.com/IvanRenatoC/transform-w4a-to-mp3.git
cd transform-w4a-to-mp3
```

Si no tienes git instalado, descárgalo desde [git-scm.com](https://git-scm.com/downloads).

---

## Paso 4 — Confirmar que no hay dependencias adicionales

Este proyecto **no usa librerías externas**. No necesitas `pip install` de nada. Para confirmarlo:

```bash
cat requirements.txt
```

El archivo está intencionalmente vacío.

---

## Paso 5 — Preparar el audio que quieres convertir

Tienes dos opciones:

**Opción A — Usar la carpeta `input/` del repositorio:**
Copia o mueve tu archivo de audio a la carpeta `input/` dentro del proyecto.

**Opción B — Apuntar directamente a la ruta del archivo (recomendada):**
No muevas nada. Usa la ruta completa o relativa al archivo directamente en el comando.

Formatos soportados: `.m4a`, `.w4a`, `.mp4`, `.aac`, `.wav`, `.flac`, `.ogg`

---

## Paso 6 — Ejecutar la conversión

Desde la raíz del repositorio (`transform-w4a-to-mp3/`), corre el script con `python3`:

### Convertir un archivo individual (guardando el MP3 en la misma carpeta del original):

```bash
python3 convert_audio.py "/ruta/al/archivo/audio.m4a" -o "/ruta/al/archivo/" --overwrite
```

**Ejemplo real:**
```bash
python3 convert_audio.py \
  "/Users/juan/Desktop/audios/capacitacion.m4a" \
  -o "/Users/juan/Desktop/audios/" \
  --overwrite
```

### Convertir todos los audios de una carpeta:

```bash
python3 convert_audio.py "/ruta/a/la/carpeta/" -o "/ruta/de/salida/" --overwrite
```

### Usar la carpeta `input/` del proyecto y guardar en `output/`:

```bash
python3 convert_audio.py input -o output
```

---

## Paso 7 — Verificar el resultado

Al terminar, el script imprime algo como:

```
Archivos encontrados: 1
Salida: /ruta/de/salida

  Convirtiendo: capacitacion.m4a
  [OK] /ruta/de/salida/capacitacion.mp3

Listo.
```

Ve a la carpeta de salida y confirma que el `.mp3` fue creado. El archivo original **no se modifica ni se elimina**.

---

## Opciones útiles del script

| Opción | Descripción | Ejemplo |
|---|---|---|
| `-o` / `--output-dir` | Carpeta donde se guardan los MP3 | `-o output` |
| `--overwrite` | Sobreescribe el MP3 si ya existe | `--overwrite` |
| `--bitrate` | Calidad del MP3 (default: `320k`) | `--bitrate 192k` |

Ver todas las opciones:
```bash
python3 convert_audio.py --help
```

---

## Problemas frecuentes

**`command not found: python`**
Usa `python3` en lugar de `python`. En macOS y Linux modernos, `python` puede no estar disponible.

**`ffmpeg no está instalado o no está disponible en el PATH`**
Sigue el Paso 2 nuevamente y verifica con `ffmpeg -version` antes de continuar.

**`No existe la ruta`**
Revisa que la ruta al archivo no tenga errores tipográficos. Si contiene espacios o caracteres especiales (tildes, ñ), asegúrate de encerrarla entre comillas dobles: `"ruta/con espacios/audio.m4a"`.

**`Extensión no compatible`**
El archivo debe tener una de estas extensiones: `.m4a`, `.w4a`, `.mp4`, `.aac`, `.wav`, `.flac`, `.ogg`.
