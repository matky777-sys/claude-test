# Przekazanie: Scenarzysta C2C → sesja lokalna na Macu

Wklej ten plik (albo napisz „przeczytaj PRZEKAZANIE.md i kontynuuj”) w nowej sesji Claude Code na Macu, otwartej w folderze z tym repozytorium.

## Cel projektu

Bot do pisania i analizy scenariuszy rolek dla agencji. Łączy:
1. wzorce rolek dwóch twórców: https://www.instagram.com/tom_pietrzyk/ i https://www.instagram.com/krzysztof_persona/ (tempo cięć, hooki, struktura, CTA, co się powtarza),
2. techniki wpływu z książki Hadnagy'ego „Socjotechnika” (gotowe: `bot/wiedza/socjotechnika.md`, 81 kart).

Bot ma działać w Centrum C2C jako skill `scenarzysta-c2c` (kopiowanie do `~/.claude/skills/` uzgadnia sesja Centrum).

## Co jest gotowe

| Plik | Co to |
|---|---|
| `bot/SKILL.md` | instrukcje bota: tryb „napisz scenariusz” i tryb „analiza” (format pliku czytany przez Centrum), twarde zasady CTC |
| `bot/wiedza/socjotechnika.md` | 81 kart technik wpływu, każda z miejscem w rolce i granicą etyczną |
| `bot/wiedza/wzorce-rolek.md` | karta rozbioru rolki + szkielet roboczy; **sekcje 2–3 do wypełnienia** |
| `bot/przyklady/` | przykładowy scenariusz (klient fikcyjny) |
| `narzedzia/analizuj_rolke.py` | rozbiór rolki: cięcia, tempo, klatki, arkusz kontaktowy, transkrypcja (faster-whisper) |

## Co zostało do zrobienia (po kolei)

1. **Zebrać rolki.** W Chrome (zalogowany Instagram, Claude in Chrome) przejrzeć oba profile, wybrać po ~20 rolek z największą liczbą wyświetleń z ostatnich 12 miesięcy. Zapisać `rolki/<twórca>/lista.csv` (`link;data;wyswietlenia;polubienia;komentarze;opis`).
2. **Pobrać je:** `yt-dlp --cookies-from-browser chrome -o "rolki/<twórca>/%(upload_date)s_%(id)s.%(ext)s" "<link>"`. Jedna naraz, z przerwami. Folder `rolki/` jest w `.gitignore`, wideo nie trafia do repo.
3. **Rozebrać:** `pip3 install faster-whisper` i `python3 narzedzia/analizuj_rolke.py rolki/<twórca> analizy/<twórca>` (wymaga ffmpeg: `brew install ffmpeg`).
4. **Wyciągnąć esencję:** dla każdej rolki obejrzeć `analizy/<twórca>/<rolka>/arkusz.jpg` i przeczytać `analiza.json` (tempo + transkrypcja), wypełnić kartę rozbioru z `wzorce-rolek.md` (sekcja 1).
5. **Pogrupować:** typy rolek → sekcja 2 (schematy z osią czasu), rzeczy wspólne i różnice twórców → sekcja 3. Zdjąć dopisek „STATUS: do uzupełnienia”.
6. **Spiąć z socjotechniką:** w każdym schemacie wskazać, które karty z `socjotechnika.md` pasują do którego bloku (HOOK, INTRYGA, POINTA, CTA).
7. **Test:** napisać 2–3 scenariusze dla prawdziwych klientów z kontekstem z Centrum i jedną analizę w formacie z `SKILL.md`.

## Zasady

- Przenosimy konstrukcję, nie cudze teksty, frazy ani wizerunek twórców.
- Twarde zasady CTC i granice etyczne są w `bot/SKILL.md`.
- **Repo:** nie wpisywać nazw klientów, zasad konkretnych klientów ani ścieżek z Maca. Kontekst klientów bot czyta z Centrum.
- Praca na gałęzi `claude/friendly-einstein-9nqjgq`.
