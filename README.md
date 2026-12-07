# Scenarzysta C2C — bot do skryptów rolek

Bot, który pisze scenariusze rolek dla klientów Create to Create, łącząc:

1. **wzorce rolek** dwóch twórców (Tom Pietrzyk, [@krzysztof_persona](https://www.instagram.com/krzysztof_persona/)) — tempo cięć, hooki, struktura, CTA,
2. **techniki wywierania wpływu** z książki Ch. Hadnagy „Socjotechnika. Sztuka zdobywania władzy nad umysłami”.

## Struktura

```
bot/
  SKILL.md                  ← instrukcje bota (działa jako Skill w Claude albo prompt projektu)
  wiedza/
    socjotechnika.md        ← karty technik wpływu (gdzie w rolce, jak, granica etyczna)
    wzorce-rolek.md         ← schematy rolek (uzupełniane po analizie)
  przyklady/                ← przykładowe scenariusze wygenerowane przez bota
narzedzia/
  analizuj_rolke.py         ← rozbiór rolki: cięcia, tempo, klatki, transkrypcja
```

## Status

| Etap | Status |
|---|---|
| Wiedza z „Socjotechniki” → 81 kart technik (rozdz. 2, 3, 5, 6) | ✅ |
| Narzędzie do rozbioru rolek | ✅ (przetestowane) |
| Pobranie rolek Pietrzyka i Persony | ⏳ czeka na pliki wideo |
| Analiza rolek → `wzorce-rolek.md` | ⏳ |
| Wdrożenie w „centrum C2C” | ⏳ |

## Jak dostarczyć rolki do analizy

Instagram nie pozwala pobierać materiałów automatycznie z serwera, więc rolki trzeba ściągnąć u siebie:

```bash
# na swoim komputerze (pip install yt-dlp)
yt-dlp -o "rolki/pietrzyk/%(upload_date)s_%(id)s.%(ext)s" "<link do rolki>"
yt-dlp -o "rolki/persona/%(upload_date)s_%(id)s.%(ext)s" "<link do rolki>"
```

Najlepiej 15–25 rolek od każdego twórcy, z przewagą tych z największą liczbą wyświetleń.
Do każdej warto dopisać w `rolki/<twórca>/wyswietlenia.txt` linię `nazwa_pliku;wyświetlenia`.

## Analiza

```bash
python3 narzedzia/analizuj_rolke.py rolki/pietrzyk analizy/pietrzyk
python3 narzedzia/analizuj_rolke.py rolki/persona  analizy/persona
```

Transkrypcja wymaga `pip install faster-whisper` i dostępu do huggingface.co (model mowy).
Bez tego dodaj `--bez-transkrypcji` — cięcia, tempo i klatki liczą się offline.

## Etyka

Przenosimy **konstrukcję** (tempo, budowę, mechanizmy), nie cudze teksty, frazy ani wizerunek.
Bot nie generuje fałszywych opinii, wyników ani sztucznej niedostępności — szczegóły w `bot/SKILL.md`.
