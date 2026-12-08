# Wzorce rolek — Tom Pietrzyk × Krzysztof (@krzysztof_persona)

> **STATUS: do uzupełnienia.** Ten plik wypełniamy po rozbiorze prawdziwych rolek
> (`narzedzia/analizuj_rolke.py` + przegląd klatek i transkrypcji).
> Do tego czasu bot korzysta z sekcji „Szkielet roboczy” na dole i **nie przypisuje**
> tych wzorców konkretnym twórcom.

## 1. Karta rozbioru jednej rolki

Każdą rolkę opisujemy w tym samym formacie, żeby dało się je porównać i pogrupować.

| Pole | Co wpisać |
|---|---|
| Twórca / link / data | |
| Wyświetlenia (w momencie analizy) | |
| Długość [s] | z `analiza.json` |
| Liczba ujęć, cięcia/s, mediana ujęcia | z `analiza.json` |
| Hook – słowa (0–3 s) | dosłownie z transkrypcji |
| Hook – obraz | co widać w 1. ujęciu (plan, ruch, tekst na ekranie) |
| Hook – typ | np. kontrowersja / liczba / obietnica / zagadka / „ty” / przerwanie wzorca |
| Struktura (bloki z czasami) | np. HOOK 0–2 s → PROBLEM 2–8 s → ZWROT 8–10 s → 3 PUNKTY 10–30 s → CTA 30–34 s |
| Moment zwrotu (re-hook) | sekunda, w której pada drugi haczyk |
| Tekst na ekranie | stały / dynamiczny napis / brak; ile słów na planszę |
| Plany i ruch kamery | gadająca głowa, B-roll, zbliżenia, przejścia |
| Dźwięk | muzyka, efekty, cisza dla akcentu |
| CTA | dosłownie + typ (komentarz / obserwuj / link / DM słowo-klucz) |
| Techniki wpływu | odnośniki do kart z `socjotechnika.md` |
| Dlaczego działa (hipoteza) | 1–2 zdania |

## 2. Schematy (po rozbiorze)

_Tu trafią pogrupowane typy rolek, np.:_

- **Schemat A — …** (n rolek, śr. długość …, śr. cięcia/s …)
  - Oś czasu: …
  - Typowy hook: …
  - Typowe CTA: …
  - Najlepszy przykład: …

## 3. Stałe elementy, które się powtarzają

_Tu trafią rzeczy wspólne dla obu twórców i różnice między nimi:_

| Element | Pietrzyk | Persona | Wniosek dla bota |
|---|---|---|---|
| Długość | | | |
| Tempo cięć | | | |
| Hook | | | |
| Re-hook | | | |
| Tekst na ekranie | | | |
| CTA | | | |

## 4. Szkielet roboczy (zanim powstanie analiza)

Uniwersalna konstrukcja rolki eksperckiej 25–45 s. Używaj jej, dopóki sekcje 2–3 są puste:

Szkielet CTC dla rolki rozmownej: **HOOK → INTRYGA → POINTA → CTA**.

| Blok | Czas | Cel | Montaż |
|---|---|---|---|
| HOOK | 0–2 s | zatrzymać kciuk: przerwanie wzorca, konkretna obietnica lub teza „pod prąd” | cięcie ≤1,5 s, tekst na ekranie = skrót hooka |
| INTRYGA | 2–10 s | „to dotyczy ciebie” + otwarta pętla: pytanie, które musi zostać domknięte | 1–3 ujęcia, zbliżenie, zmiana planu przy pętli |
| POINTA | 10–30 s | domknięcie pętli: 1–3 konkrety, historia, demonstracja, dowód (liczba, przed/po) | cięcie co 1,5–3 s, B-roll |
| CTA | ostatnie 3–5 s | jedna prosta akcja zgodna z zasadami klienta | tekst na ekranie + mowa |
