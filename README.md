# transform-w4a-to-mp3

Script Python genérico para convertir archivos de audio locales a **MP3 de alta calidad** (320 kbps por defecto) usando `ffmpeg`.

Soporta los formatos: `.m4a`, `.w4a`, `.mp4`, `.aac`, `.wav`, `.flac`, `.ogg`.

---

## Requisitos

### 1. Python 3.9+

Descárgalo desde [python.org](https://www.python.org/downloads/).

Verifica tu versión:
```bash
python --version
```

### 2. ffmpeg

**macOS (Homebrew):**
```bash
brew install ffmpeg
```

**Ubuntu / Debian:**
```bash
sudo apt update && sudo apt install ffmpeg
```

**Windows:**
Descarga el ejecutable desde [ffmpeg.org/download.html](https://ffmpeg.org/download.html) y agrégalo al PATH del sistema.

Verifica la instalación:
```bash
ffmpeg -version
```

### 3. Dependencias Python

Este proyecto **no requiere paquetes externos**. Usa solo la biblioteca estándar de Python.

```bash
# Opcional: clonar el repo
git clone https://github.com/IvanRenatoC/transform-w4a-to-mp3.git
cd transform-w4a-to-mp3
```

---

## Uso

### Convertir todos los audios de una carpeta

```bash
python convert_audio.py input -o output
```

Coloca tus archivos de audio en la carpeta `input/` y los MP3 aparecerán en `output/`.

### Convertir un archivo individual

```bash
python convert_audio.py input/audio.m4a -o output
```

### Sobrescribir archivos MP3 existentes

Por defecto, si ya existe un `.mp3` con el mismo nombre en la carpeta de salida, se salta. Para forzar la conversión:

```bash
python convert_audio.py input -o output --overwrite
```

### Cambiar el bitrate

Por defecto se usa `320k` (máxima calidad estándar). Puedes reducirlo si necesitas archivos más livianos:

```bash
python convert_audio.py input -o output --bitrate 192k
```

### Ayuda completa

```bash
python convert_audio.py --help
```

---

## Estructura del proyecto

```
transform-w4a-to-mp3/
├── convert_audio.py     # Script principal
├── requirements.txt     # Sin dependencias externas
├── .gitignore           # Excluye audios y carpetas input/output
├── input/               # Carpeta de entrada (pon tus audios aquí)
│   └── .gitkeep
├── output/              # Carpeta de salida (se crea automáticamente)
│   └── .gitkeep
└── README.md
```

---

## Ejemplo con archivos específicos

Para convertir los audios de capacitación ubicados en `sprint2/material-capacitaciones/audios/`:

```bash
python convert_audio.py \
  "/Users/TU_USUARIO/ruta/sprint2/material-capacitaciones/audios" \
  -o "/Users/TU_USUARIO/ruta/sprint2/material-capacitaciones/audios" \
  --overwrite
```

Esto generará, en la misma carpeta:
- `Sesión 1 - Introducción a la IA y seguridad On Premise.mp3`
- `Sesion 2 (Delphos) - Asistente de GenIA para el trabajo diario.mp3`
- `Sesión 3 - Prompt Engineering.mp3`

O usando rutas relativas desde la raíz del proyecto:

```bash
python convert_audio.py \
  "../../sprint2/material-capacitaciones/audios" \
  -o "../../sprint2/material-capacitaciones/audios" \
  --overwrite
```

---

## Notas

- Los archivos originales **no se modifican ni eliminan**.
- El nombre del MP3 generado es idéntico al nombre base del archivo original.
- Si una carpeta de salida no existe, se crea automáticamente.
- Los audios **nunca se suben al repositorio** (`.gitignore` los excluye).

---

## Licencia

MIT
