#!/usr/bin/env python3
"""Rozbiór rolki na dane do analizy pacingu.

Dla każdego pliku wideo (mp4/mov) w podanym folderze:
  1. wykrywa cięcia (ffmpeg, scene detection),
  2. liczy tempo: liczba ujęć, średnia / mediana długości ujęcia, cięcia na sekundę,
     długość pierwszego ujęcia (hook wizualny),
  3. zapisuje po jednej klatce z każdego ujęcia + arkusz kontaktowy (siatka klatek),
  4. jeśli zainstalowany jest faster-whisper, robi transkrypcję z czasami.

Wynik: <wyjście>/<nazwa_rolki>/analiza.json, klatki/*.jpg, arkusz.jpg

Użycie:
  python3 analizuj_rolke.py <folder_z_rolkami> <folder_wyjściowy> [--prog 0.30] [--bez-transkrypcji]
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import statistics
import subprocess
import sys
from pathlib import Path

WIDEO = {".mp4", ".mov", ".m4v", ".webm", ".mkv"}


def czas_trwania(plik: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", str(plik)],
        capture_output=True, text=True, check=True).stdout.strip()
    return float(out)


def wykryj_ciecia(plik: Path, prog: float) -> list[float]:
    proc = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(plik), "-an",
         "-vf", f"select='gt(scene,{prog})',showinfo", "-f", "null", "-"],
        capture_output=True, text=True)
    czasy = [float(m) for m in re.findall(r"pts_time:([0-9.]+)", proc.stderr)]
    # odrzuć cięcia bliżej niż 0.25 s od poprzedniego (migotanie, przejścia)
    wynik: list[float] = []
    for t in czasy:
        if not wynik or t - wynik[-1] >= 0.25:
            wynik.append(round(t, 2))
    return wynik


def zapisz_klatki(plik: Path, ujecia: list[tuple[float, float]], folder: Path) -> list[str]:
    folder.mkdir(parents=True, exist_ok=True)
    pliki = []
    for i, (start, koniec) in enumerate(ujecia, 1):
        t = start + min(0.4, (koniec - start) / 2)
        cel = folder / f"{i:02d}_{start:06.2f}s.jpg"
        subprocess.run(
            ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{t:.2f}",
             "-i", str(plik), "-frames:v", "1", "-vf", "scale=360:-2", str(cel)],
            check=True)
        pliki.append(cel.name)
    return pliki


def arkusz(folder_klatek: Path, cel: Path, ile: int) -> None:
    kolumny = 6
    wiersze = max(1, -(-ile // kolumny))
    subprocess.run(
        ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-pattern_type", "glob",
         "-i", str(folder_klatek / "*.jpg"),
         "-vf", f"scale=240:-2,tile={kolumny}x{wiersze}:padding=4:color=white",
         "-frames:v", "1", str(cel)],
        check=False)


def transkrypcja(plik: Path) -> list[dict] | None:
    try:
        from faster_whisper import WhisperModel  # type: ignore
    except ImportError:
        return None
    model = WhisperModel("small", device="cpu", compute_type="int8")
    segmenty, _ = model.transcribe(str(plik), language="pl", word_timestamps=False)
    return [{"start": round(s.start, 2), "koniec": round(s.end, 2), "tekst": s.text.strip()}
            for s in segmenty]


def analizuj(plik: Path, wyjscie: Path, prog: float, z_transkrypcja: bool) -> dict:
    dlugosc = czas_trwania(plik)
    ciecia = wykryj_ciecia(plik, prog)
    granice = [0.0] + ciecia + [round(dlugosc, 2)]
    ujecia = [(granice[i], granice[i + 1]) for i in range(len(granice) - 1)
              if granice[i + 1] - granice[i] > 0.05]
    dl_ujec = [round(k - s, 2) for s, k in ujecia]

    folder = wyjscie / plik.stem
    klatki = zapisz_klatki(plik, ujecia, folder / "klatki")
    arkusz(folder / "klatki", folder / "arkusz.jpg", len(klatki))

    dane = {
        "plik": plik.name,
        "dlugosc_s": round(dlugosc, 2),
        "liczba_ujec": len(ujecia),
        "ciecia_na_sekunde": round(len(ciecia) / dlugosc, 2) if dlugosc else 0,
        "srednie_ujecie_s": round(statistics.mean(dl_ujec), 2) if dl_ujec else 0,
        "mediana_ujecia_s": round(statistics.median(dl_ujec), 2) if dl_ujec else 0,
        "pierwsze_ujecie_s": dl_ujec[0] if dl_ujec else 0,
        "ciecia_w_pierwszych_3s": sum(1 for c in ciecia if c <= 3.0),
        "ujecia": [{"nr": i + 1, "start": s, "koniec": k, "dlugosc": d, "klatka": kl}
                   for i, ((s, k), d, kl) in enumerate(zip(ujecia, dl_ujec, klatki))],
        "transkrypcja": transkrypcja(plik) if z_transkrypcja else None,
    }
    (folder / "analiza.json").write_text(json.dumps(dane, ensure_ascii=False, indent=2))
    return dane


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("wejscie", type=Path)
    ap.add_argument("wyjscie", type=Path)
    ap.add_argument("--prog", type=float, default=0.30,
                    help="czułość wykrywania cięć 0–1 (niżej = więcej cięć)")
    ap.add_argument("--bez-transkrypcji", action="store_true")
    a = ap.parse_args()

    if not shutil.which("ffmpeg"):
        sys.exit("Brak ffmpeg w systemie.")
    pliki = sorted(p for p in a.wejscie.rglob("*") if p.suffix.lower() in WIDEO)
    if not pliki:
        sys.exit(f"Brak plików wideo w {a.wejscie}")

    zbiorczo = []
    for p in pliki:
        print(f"→ {p.name}", flush=True)
        d = analizuj(p, a.wyjscie, a.prog, not a.bez_transkrypcji)
        zbiorczo.append({k: v for k, v in d.items() if k not in ("ujecia", "transkrypcja")})

    (a.wyjscie / "podsumowanie.json").write_text(
        json.dumps(zbiorczo, ensure_ascii=False, indent=2))
    print(f"Gotowe: {len(pliki)} rolek → {a.wyjscie}")


if __name__ == "__main__":
    main()
