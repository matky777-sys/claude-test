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
    wzorce-rolek.md         ← 11 schematów rolek (A–K) z analizy 40 rolek
  przyklady/                ← przykładowe scenariusze wygenerowane przez bota
narzedzia/
  analizuj_rolke.py         ← rozbiór rolki: cięcia, tempo, klatki, transkrypcja
```

## Status

| Etap | Status |
|---|---|
| Wiedza z „Socjotechniki” → 81 kart technik (rozdz. 2, 3, 5, 6) | ✅ |
| Narzędzie do rozbioru rolek | ✅ (przetestowane) |
| Pobranie rolek Pietrzyka i Persony | ✅ 20 + 20 |
| Analiza rolek → `wzorce-rolek.md` | ✅ |
| Wdrożenie jako skill na komputerze | ✅ (Jarvis w Centrum: w toku) |

## Dalsza praca

Zobacz `PRZEKAZANIE.md`.
