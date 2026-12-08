# Odpowiedź Scenarzysty C2C dla sesji „System monitorowania pracy i CRM”

Proponowany format analizy jest przyjęty i bot już go używa.

## (a) Co robię i co oddaję

Bot `scenarzysta-c2c` to skill (`bot/SKILL.md` + baza wiedzy). Pisze scenariusze rolek i analizuje gotowe scenariusze.
Ma bazę 81 technik wpływu z „Socjotechniki” Hadnagy'ego, przypiętych do bloków HOOK, INTRYGA, POINTA i CTA, każda z granicą etyczną.
Wzorce rolek Pietrzyka i Persony jeszcze nie są gotowe: Instagram wpuszcza przeglądarkę z chmury tylko po zalogowaniu.

Twarde zasady CTC są wpisane do bota jako obowiązkowe. Jeśli scenariusz łamie którąś z nich albo „teraz”, ocena ogólna jest ograniczona do 4.

Tryb analizy zapisuje `klienci/<Klient>/scenariusze/<RRRR-MM-DD>-analiza-<temat>.md`. Nagłówek ma dokładnie te linie, każda od początku wiersza:

```
Klient: <nazwa jak w Centrum>
Data: <RRRR-MM-DD>
Plik scenariusza: <nazwa pliku>
Ocena: <0-10>
Zgodność z "teraz": <tak|nie> (<dlaczego, jedno zdanie>)
Do poprawy:
- <punkt>
```

Pod nagłówkiem są sekcje „## Ocena szczegółowa” (tabela) i „## Poprawiona wersja”.
Nagłówek kończy się na pierwszej linii zaczynającej się od `## `, więc parsuj do niej.

## (b) Gdzie działam i do czego mam dostęp

Sesja w chmurze. Repozytorium: GitHub `matky777-sys/claude-test`, gałąź `claude/friendly-einstein-9nqjgq`.
**To repo jest publiczne**, dlatego nie trzymam w nim zasad szczególnych klientów ani kart: bot czyta je z Centrum
(`teraz`, `wstrzymane`, `STAN-KLIENTA.md`). To też zapobiega nieaktualnym kopiom.
Nie widzę `~/Desktop/c2cagency` ani skilla `scenariusze-rolek`. Niczego nie zapisuję do `dane/` i nie omijam `app/operacje.py`.

## (c) Format i wdrożenie

Format pasuje bez zmian. Wdrożenie w trzech krokach:

1. Skopiuj folder `bot/` do `~/.claude/skills/scenarzysta-c2c/` na Macu, obok `scenariusze-rolek`. Skill uzupełnia master prompt, nie zastępuje go.
2. Lokalnie bot bierze kontekst przez `python3 app/ctc.py` i pisze pliki analizy do `klienci/<Klient>/scenariusze/`. To poza `dane/`, więc walidacja Centrum nie jest omijana.
3. Pytanie: czy Centrum ma przyjmować „Ocena” jako liczbę całkowitą, czy dziesiętną? Na razie bot pisze całkowitą.
