from pathlib import Path
import argparse
import shutil
import subprocess
import sys

SUPPORTED_EXTENSIONS = {".w4a", ".m4a", ".mp4", ".aac", ".wav", ".flac", ".ogg"}


def check_ffmpeg() -> None:
    if shutil.which("ffmpeg") is None:
        raise RuntimeError(
            "ffmpeg no está instalado o no está disponible en el PATH.\n"
            "Instálalo antes de convertir audios.\n"
            "  macOS:   brew install ffmpeg\n"
            "  Ubuntu:  sudo apt install ffmpeg\n"
            "  Windows: https://ffmpeg.org/download.html"
        )


def convert_to_mp3(
    input_file: Path,
    output_dir: Path,
    bitrate: str,
    overwrite: bool,
) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / f"{input_file.stem}.mp3"

    if output_file.exists() and not overwrite:
        print(f"  Saltando (ya existe): {output_file}")
        return

    command = [
        "ffmpeg",
        "-y" if overwrite else "-n",
        "-i", str(input_file),
        "-vn",
        "-codec:a", "libmp3lame",
        "-b:a", bitrate,
        str(output_file),
    ]

    print(f"  Convirtiendo: {input_file.name}")
    result = subprocess.run(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )

    if result.returncode != 0:
        print(f"  [ERROR] No se pudo convertir: {input_file.name}")
        print(f"  {result.stderr.strip().splitlines()[-1] if result.stderr.strip() else ''}")
        return

    print(f"  [OK] {output_file}")


def collect_audio_files(input_path: Path) -> list[Path]:
    if not input_path.exists():
        raise FileNotFoundError(f"No existe la ruta: {input_path}")

    if input_path.is_file():
        if input_path.suffix.lower() in SUPPORTED_EXTENSIONS:
            return [input_path]
        raise ValueError(
            f"Extensión no compatible: '{input_path.suffix}'\n"
            f"Extensiones soportadas: {', '.join(sorted(SUPPORTED_EXTENSIONS))}"
        )

    if input_path.is_dir():
        files = [
            f for f in sorted(input_path.iterdir())
            if f.is_file() and f.suffix.lower() in SUPPORTED_EXTENSIONS
        ]
        return files

    raise FileNotFoundError(f"No existe la ruta: {input_path}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Convierte audios locales a MP3 usando ffmpeg.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos:
  Convertir todos los audios de una carpeta:
    python convert_audio.py input -o output

  Convertir un archivo individual:
    python convert_audio.py input/audio.m4a -o output

  Sobrescribir archivos existentes:
    python convert_audio.py input -o output --overwrite

  Usar bitrate personalizado:
    python convert_audio.py input -o output --bitrate 192k
        """,
    )
    parser.add_argument(
        "input",
        help="Archivo de audio o carpeta con audios a convertir.",
    )
    parser.add_argument(
        "-o", "--output-dir",
        default="output",
        help="Carpeta donde se guardarán los MP3. Por defecto: output",
    )
    parser.add_argument(
        "--bitrate",
        default="320k",
        help="Bitrate del MP3. Por defecto: 320k (máxima calidad)",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Sobrescribe archivos MP3 existentes en el destino.",
    )

    args = parser.parse_args()

    try:
        check_ffmpeg()

        input_path = Path(args.input)
        output_dir = Path(args.output_dir)

        audio_files = collect_audio_files(input_path)

        if not audio_files:
            print(
                f"No se encontraron archivos de audio compatibles en: {input_path}\n"
                f"Extensiones soportadas: {', '.join(sorted(SUPPORTED_EXTENSIONS))}"
            )
            sys.exit(0)

        print(f"\nArchivos encontrados: {len(audio_files)}")
        print(f"Salida: {output_dir.resolve()}\n")

        for audio_file in audio_files:
            convert_to_mp3(
                input_file=audio_file,
                output_dir=output_dir,
                bitrate=args.bitrate,
                overwrite=args.overwrite,
            )

        print("\nListo.")

    except (FileNotFoundError, ValueError, RuntimeError) as exc:
        print(f"\nError: {exc}")
        sys.exit(1)


if __name__ == "__main__":
    main()
