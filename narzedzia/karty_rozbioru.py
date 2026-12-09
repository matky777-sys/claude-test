#!/usr/bin/env python3
"""Buduje karty rozbioru dla sekcji 1 wzorce-rolek.md.

Czyta:
  analizy/<twórca>/<rolka>/analiza.json  — metryki tempa + transkrypcja
  rolki/<twórca>/lista.csv               — link, data, wyswietlenia, polubienia, komentarze, opis

Wypisuje jedną kartę w markdownie na STDOUT dla każdej rolki w analizach.

Użycie:
  python3 narzedzia/karty_rozbioru.py tom_pietrzyk
  python3 narzedzia/karty_rozbioru.py krzysztof_persona
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def wczytaj_liste(tworca: str) -> dict[str, dict]:
    sciezka = ROOT / "rolki" / tworca / "lista.csv"
    dane: dict[str, dict] = {}
    if not sciezka.exists():
        return dane
    with sciezka.open() as f:
        reader = csv.DictReader(f, delimiter=";")
        for row in reader:
            link = (row.get("link") or "").rstrip("/")
            shortcode = link.rsplit("/", 1)[-1]
            dane[shortcode] = row
    return dane


def hook_slowa(transkrypcja: list[dict] | None, do_s: float = 3.0) -> str:
    if not transkrypcja:
        return "(brak transkrypcji)"
    kawalki: list[str] = []
    for seg in transkrypcja:
        if seg["start"] > do_s:
            break
        kawalki.append(seg["tekst"].strip())
    return " ".join(kawalki).strip() or "(brak)"


def pierwsze_segmenty(transkrypcja: list[dict] | None, do_s: float) -> str:
    if not transkrypcja:
        return "(brak)"
    lines = []
    for seg in transkrypcja:
        if seg["start"] > do_s:
            break
        lines.append(f"  [{seg['start']}-{seg['koniec']}] {seg['tekst'].strip()}")
    return "\n".join(lines)


def czas_kropka(s: float) -> str:
    return f"{s:.1f}s".replace(".", ",")


def znajdz_cta(transkrypcja: list[dict] | None, dlugosc: float) -> str:
    if not transkrypcja:
        return "(brak transkrypcji)"
    prog = max(0.0, dlugosc - 8.0)
    teksty = [s["tekst"].strip() for s in transkrypcja if s["start"] >= prog]
    return " ".join(teksty).strip() or "(brak)"


def znajdz_sub(analizy_dir: Path, shortcode: str) -> Path | None:
    for sub in analizy_dir.iterdir():
        if not sub.is_dir():
            continue
        # Format foldera: <data>_<shortcode> lub <shortcode>
        nazwa = sub.name
        if nazwa == shortcode or nazwa.endswith(f"_{shortcode}"):
            return sub
    return None


def karta(tworca: str, analizy_dir: Path, shortcode: str, meta: dict | None) -> str:
    sub = znajdz_sub(analizy_dir, shortcode)
    if not sub or not (sub / "analiza.json").exists():
        return f"<!-- Brak analiza.json dla {shortcode} -->\n"
    dane = json.loads((sub / "analiza.json").read_text())
    tr = dane.get("transkrypcja") or []
    dlugosc = dane.get("dlugosc_s", 0)
    link = (meta or {}).get("link", "")
    data = (meta or {}).get("data", "")
    views = (meta or {}).get("wyswietlenia", "")
    likes = (meta or {}).get("polubienia", "")
    comments = (meta or {}).get("komentarze", "")
    opis = ((meta or {}).get("opis", "")).strip()
    return (
        f"### {tworca} · {shortcode}\n\n"
        f"| Pole | Wartość |\n"
        f"|---|---|\n"
        f"| Link | {link} |\n"
        f"| Data | {data} |\n"
        f"| Wyświetlenia / polubienia / komentarze | {views} / {likes} / {comments} |\n"
        f"| Długość | {dlugosc} s |\n"
        f"| Liczba ujęć · cięcia/s · mediana ujęcia | {dane.get('liczba_ujec')} · {dane.get('ciecia_na_sekunde')} · {dane.get('mediana_ujecia_s')} s |\n"
        f"| Hook — długość 1. ujęcia | {dane.get('pierwsze_ujecie_s')} s (cięć w pierwszych 3 s: {dane.get('ciecia_w_pierwszych_3s')}) |\n"
        f"| Hook — słowa (0–3 s) | {hook_slowa(tr, 3.0)} |\n"
        f"| Końcówka / CTA — ostatnie 8 s | {znajdz_cta(tr, dlugosc)} |\n"
        f"| Opis pod rolkę | {opis[:200]}{'…' if len(opis) > 200 else ''} |\n"
        f"| Arkusz klatek | `{sub.relative_to(ROOT)}/arkusz.jpg` |\n\n"
        f"**Pierwsze 10 s transkrypcji:**\n```\n{pierwsze_segmenty(tr, 10.0)}\n```\n\n"
    )


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit("Użycie: karty_rozbioru.py <twórca>")
    tworca = sys.argv[1]
    lista = wczytaj_liste(tworca)
    analizy_dir = ROOT / "analizy" / tworca
    if not analizy_dir.exists():
        sys.exit(f"Brak {analizy_dir}")
    # Kolejność jak w lista.csv (po wyświetleniach malejąco)
    wypisane: set[str] = set()
    for shortcode, meta in lista.items():
        print(karta(tworca, analizy_dir, shortcode, meta))
        wypisane.add(shortcode)
    # Rolki z analizy, które nie są w lista.csv (nie powinny być)
    for sub in sorted(analizy_dir.iterdir()):
        if not sub.is_dir():
            continue
        # Format foldera: <data>_<shortcode>
        shortcode = sub.name.split("_", 1)[-1] if "_" in sub.name else sub.name
        if shortcode in wypisane:
            continue
        print(karta(tworca, analizy_dir, shortcode, None))


if __name__ == "__main__":
    main()
