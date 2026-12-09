# Przekazanie: Scenarzysta C2C → sesja w aplikacji Claude (desktop)

Stan na 2026-12-09. Etap budowy bota jest zamknięty: rolki są przeanalizowane, bot działa jako skill. Teraz bot pracuje jako konsultant w sesji na komputerze.

Pełne, szczegółowe przekazanie z kontekstem klientów leży **poza repo**, lokalnie: `analizy/PRZEKAZANIE-DESKTOP.md` (folder `analizy/` nie trafia na GitHub). Nowa sesja czyta najpierw tamten plik.

## Co jest gotowe

| Element | Stan |
|---|---|
| Analiza 20 + 20 rolek (Tom Pietrzyk, Krzysztof Persona) | gotowa; surowe dane lokalnie w `rolki/` i `analizy/` |
| `bot/wiedza/wzorce-rolek.md` | 11 schematów A–K, porównanie twórców, mapa „blok → techniki”, szkielet awaryjny |
| `bot/wiedza/socjotechnika.md` | 81 kart technik wpływu, numery 1–81 |
| `bot/SKILL.md` | tryb „napisz scenariusz” (schemat, tempo wg typu klienta, liczenie słów, krok „Głos z ChatGPT”) i tryb „analiza” (format czytany przez Centrum) |
| `narzedzia/analizuj_rolke.py`, `narzedzia/karty_rozbioru.py` | rozbiór rolek i generowanie kart |
| Skill zainstalowany w `~/.claude/skills/scenarzysta-c2c/` | kopia folderu `bot/`; po każdej zmianie w `bot/` trzeba ją odświeżyć |

## Jak odświeżyć zainstalowany skill po zmianach

```bash
git pull
rsync -a --delete bot/ ~/.claude/skills/scenarzysta-c2c/
diff -rq bot ~/.claude/skills/scenarzysta-c2c && echo OK
```

## Zasady

- Przenosimy konstrukcję rolek, nie cudze teksty, frazy ani wizerunek twórców.
- Twarde zasady CTC i granice etyczne są w `bot/SKILL.md`.
- **Repo jest publiczne:** żadnych nazw klientów, zasad konkretnych klientów, linków do rozmów ChatGPT ani pieniędzy. Kontekst klientów bot czyta z Centrum.
- Praca na gałęzi `claude/friendly-einstein-9nqjgq`.
