# Podsumowanie analizy rolek Tom × Persona (2026-12-08)

Pełna realizacja kroków 1–6 z `PRZEKAZANIE.md` na sesji lokalnej Mac.

## Wynik

| Produkt | Lokalizacja | Status |
|---|---|---|
| Lista top 20 rolek Toma | `rolki/tom_pietrzyk/lista.csv` | gotowe (link, data, wyświetlenia, polubienia, komentarze, opis) |
| Lista top 20 rolek Persony | `rolki/krzysztof_persona/lista.csv` | gotowe, po weryfikacji własności (z 102 rolek na stronie `/reels/` 77 należy do Persony; pozostałe 25 to kolaby/remiksy innych kont, odfiltrowane) |
| Pobrane rolki (nie w repo, `.gitignore`) | `rolki/tom_pietrzyk/*.mp4`, `rolki/krzysztof_persona/*.mp4` | 20 + 20 |
| Analizy techniczne (nie w repo) | `analizy/<twórca>/<rolka>/{analiza.json,arkusz.jpg,klatki/}` | 20 + 20, metryki tempa + transkrypcja faster-whisper small |
| Szczegółowe karty rozbioru (nie w repo) | `analizy/karty-tom_pietrzyk.md`, `analizy/karty-krzysztof_persona.md` | 40 kart, generowane z `narzedzia/karty_rozbioru.py` |
| Synteza w `wiedza/wzorce-rolek.md` | `bot/wiedza/wzorce-rolek.md` | sekcje 1 (zestawienie), 2 (11 schematów A–K), 3 (porównanie i spięcie z socjotechniką), 4 (szkielet roboczy). Dopisek STATUS: do uzupełnienia usunięty. |

## Co z tego wynika dla bota

**Bot ma teraz konkretne schematy do nazwania.** Zamiast szkieletu roboczego (HOOK → INTRYGA → POINTA → CTA bez twarzy) może dobrać jeden z 11 schematów do briefu klienta:

- **A** Fotobitwa / sesja fotograficzna (format serialu, cliffhanger na jutro)
- **B** Sponsorowana szybka reklama (lifestyle, 0,5–1,4 cięć/s)
- **C** Osobista historia / milestone (liczba w hooku, pętla w drugiej rolce)
- **D** Manifest / opinia (teza pod prąd, jedno ujęcie, zero CTA)
- **E** Demo porównawcze A/B/C (14–26 s, „Tak wygląda…”)
- **F** Dokumentacja wydarzenia na żywo
- **G** Mikro-skit / muzyczny mem (<10 s)
- **H** Autoreklama produktu (hook problemu → demo → słowo klucz → DM)
- **I** Sekret / mit branżowy (recykling działa po 12 msc)
- **J** Showcase artystyczny (cinematic, brak CTA)
- **K** Tutorial techniczny long-form (jedno ujęcie, pacing 0,15 cięć/s)

**Mapa Blok → techniki wpływu** z sekcji 3.3 `wzorce-rolek.md` daje gotowe zestawy kart z `socjotechnika.md` dla HOOK / INTRYGA / POINTA / CTA — po jednej mocnej technice na blok.

## Kluczowe różnice Tom × Persona (dla briefingu)

| Wymiar | Tom | Persona |
|---|---|---|
| Rola | lifestyle / fotograf / „wideo-tygrys” | ekspert techniczny / edukator |
| Mediana długości rolki | 55 s | 46 s |
| Tempo (cięć/s) | 0,33 (cięcie co 3 s) | 0,15 (cięcie co 7 s) |
| Hook — typ | liczba, binarna stawka, gra | teza pod prąd, obietnica sekretu, demonstracja |
| CTA dominujący | „zaobserwuj, bo jutro…” (seria) | „skomentuj PRESETY, wyślę link” (słowo klucz → DM) |
| Dźwięk | muzyka często pierwszy plan | głos pierwszy plan, muzyka tło |

**Dla klientów CTC:** jeśli klient to ekspert (edukator, profesjonalista, konsultant), pacing i gramatyka Persony; jeśli klient to lifestyle, osobowość publiczna, marka konsumencka — pacing Toma.

## Co odkryliśmy po drodze, a nie było w planie

1. **Instagram miesza rolki remiksów/kolabów na profilu `/reels/`.** Spośród 102 rolek wyświetlanych na profilu Persony tylko 77 ma go jako właściciela (reszta to kolaby/remiksy innych kont). Filtrowanie po właścicielu zrobiliśmy na etapie zbierania `lista.csv`.
2. **Zbieranie listy przez stronę `/reels/` wymaga przewijania w pętli z poczekiwaniem na lazy-load** — naiwny jedno-pass `querySelectorAll` oddaje tylko ostatnie ~20 widocznych kafli (DOM virtualization).
3. **Python 3.9 Mac nie trawi `list[dict] | None`** — poprawiono w `narzedzia/analizuj_rolke.py` przez `from __future__ import annotations`.
4. **Faster-whisper small jest wystarczający po polsku**, ale transkrypcja nieludzkiej jakości dla rolek bez narracji (music-video w stylu B). Dla takich rolek tekst na ekranie w kadrze niesie więcej niż audio — rozważyć OCR arkusza klatek w kolejnej iteracji.
5. **Dwie osobne grupy wyświetleń:** Tom 400 tys. – 5,2 mln, Persona 23 tys. – 131 tys. To różne skale. Nie porównuj „najlepszego Persony” z „medianą Toma” jako wartości absolutnych — porównuj stylem.

## Co pozostało (krok 7 z PRZEKAZANIE.md)

- Napisać 2–3 scenariusze dla **prawdziwych** klientów z kontekstem z Centrum (kart klientów), używając schematów A–K.
- Zrobić jedną analizę istniejącego scenariusza w formacie z `SKILL.md`.
- Testowe uruchomienia robi sesja Centrum po skopiowaniu skill do `~/.claude/skills/`.

## Narzędzia dopisane w tej sesji

- `narzedzia/karty_rozbioru.py` — generuje karty rozbioru z `analizy/<twórca>/<rolka>/analiza.json` + `rolki/<twórca>/lista.csv`.
- `narzedzia/analizuj_rolke.py` — dodany `from __future__ import annotations` dla zgodności z Python 3.9.
- `.claude/settings.local.json` — rozszerzony o reguły `allow` dla yt-dlp (z cookies z Chrome), python3 analizuj_rolke.py, pip3 faster-whisper, ffmpeg/ffprobe oraz typowe narzędzia tylko-do-odczytu.

## Poprawki po przeglądzie (sesja w chmurze)

- Karty części II `socjotechnika.md` dostały numery 50–81. Odwołania w `wzorce-rolek.md` (wcześniej #65–#91, nieistniejące) przepisane na właściwe karty.
- Schemat A: n = 8, nie 7. Szkielet roboczy: HOOK 0–3 s, spójnie z sekcją 3.3.
- Dopisana uwaga, że cytaty hooków pochodzą z automatycznej transkrypcji.
- `SKILL.md`: bot wybiera jeden schemat A–K, dobiera tempo do typu klienta i nie proponuje domyślnie schematów B i G.
