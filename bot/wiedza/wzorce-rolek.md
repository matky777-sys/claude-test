# Wzorce rolek — Tom Pietrzyk × Krzysztof Persona

Analiza po rozbiorze 20 + 20 rolek o największych wyświetleniach z ostatnich ~12 miesięcy (stan na 2026-12-08).
Cytaty hooków pochodzą z automatycznej transkrypcji (faster-whisper) i mogą mieć przekręcone słowa: traktuj je jako konstrukcję, nie dosłowny tekst. Rolek nie kopiujemy, przenosimy schemat.
Dane techniczne (długość, liczba ujęć, tempo cięć, pierwsze ujęcie) z `narzedzia/analizuj_rolke.py` + transkrypcja faster-whisper.

Pełne karty każdej rolki (metryki + 10 s transkrypcji + link do arkusza klatek) są w gitignored folderze:
- `analizy/karty-tom_pietrzyk.md`
- `analizy/karty-krzysztof_persona.md`
- `analizy/<twórca>/<rolka>/arkusz.jpg` — arkusz kontaktowy klatek
- `analizy/<twórca>/<rolka>/analiza.json` — metryki + transkrypcja

Przy czytaniu metryk kieruj się zasadą: **mediana ujęcia** mówi więcej niż „średnia”, bo rolki Toma i Persony są bardzo niesymetryczne (długi hook + galeria krótkich ujęć albo odwrotnie: jedno długie ujęcie całej rolki).

## 1. Zestawienie kart rozbioru

Legenda: `s/c` = cięć na sekundę, `med` = mediana ujęcia w sekundach, `1u` = długość pierwszego ujęcia (hook wizualny), `C@3` = cięcia w pierwszych 3 s, `typ` = schemat z sekcji 2.

### Tom Pietrzyk (20 rolek, zakres wyświetleń 396 tys. – 5,2 mln)

| Shortcode | Data | Views | Długość | Ujęć · s/c · med | 1u · C@3 | Typ (sekcja 2) |
|---|---|---|---|---|---|---|
| DZpMklaMUyv | 2026-06-16 | 5,2M | 27,1 s | 38 · 1,36 · 0,48 | 0,9 · 5 | B Sponsorowana szybka reklama |
| DI813WeNIoh | 2025-04-27 | 1,6M | 76,8 s | 27 · 0,34 · 2,04 | 6,5 · 0 | C Osobista historia / milestone |
| DHjO9_ytdfw | 2025-03-23 | 1,4M | 46,6 s | 4 · 0,06 · 11,46 | 9,8 · 0 | C Osobista historia / milestone |
| DbbR8iWMKvu | 2026-07-30 | 1,2M | 52,7 s | 36 · 0,66 · 0,66 | 5,2 · 0 | B Sponsorowana szybka reklama |
| DbgYwfTo6fG | 2026-08-01 | 946k | 34,3 s | 2 · 0,03 · 17,16 | 29,7 · 0 | D Manifest / opinia |
| DeH2-F1M8lk | 2026-10-05 | 827k | 68,1 s | 19 · 0,26 · 3,6 | 6,0 · 0 | A Fotobitwa / sesja fotograficzna |
| DJOytJcIQXT | 2025-05-04 | 786k | 25,2 s | 1 · 0,0 · 25,16 | 25,2 · 0 | F Dokumentacja wydarzenia na żywo |
| DYhs56HMyfb | 2026-05-19 | 741k | 39,6 s | 21 · 0,51 · 1,44 | 2,7 · 1 | B Sponsorowana szybka reklama |
| DRr86REDBS8 | 2025-11-30 | 588k | 59,3 s | 11 · 0,17 · 3,56 | 8,7 · 0 | D Manifest / opinia |
| DFOMD0FtRnK | 2025-01-24 | 581k | 26,4 s | 9 · 0,30 · 2,4 | 2,3 · 1 | A Fotobitwa / sesja fotograficzna |
| DIhGqmbxHqq | 2025-04-16 | 575k | 68,2 s | 32 · 0,45 · 2,12 | 5,4 · 0 | A Fotobitwa / sesja fotograficzna |
| DO_K6igjD-A | 2025-09-24 | 525k | 54,8 s | 30 · 0,53 · 1,11 | 4,7 · 0 | A Fotobitwa / sesja fotograficzna |
| DFQtrwJN93a | 2025-01-25 | 492k | 6,9 s | 5 · 0,58 · 1,72 | 0,9 · 2 | G Mikro-skit / mem |
| DEN6dc6tJdO | 2024-12-30 | 481k | 66,5 s | 13 · 0,18 · 3,72 | 2,8 · 1 | A Fotobitwa / sesja fotograficzna |
| DbNWH9cMa0Y | 2026-07-25 | 478k | 72,4 s | 30 · 0,40 · 2,08 | 8,4 · 0 | A Fotobitwa / sesja fotograficzna |
| DKxHBVvt4r9 | 2025-06-11 | 469k | 55,1 s | 20 · 0,34 · 1,96 | 2,7 · 1 | A Fotobitwa / sesja fotograficzna |
| DI6tYEOsPTn | 2025-04-26 | 438k | 54,6 s | 10 · 0,16 · 5,76 | 5,3 · 0 | H Autoreklama produktu |
| DfpntEVNzjw | 2026-11-12 | 437k | 50,7 s | 28 · 0,53 · 1,44 | 3,4 · 0 | A Fotobitwa / sesja fotograficzna |
| DSDlqr0jDll | 2025-12-09 | 423k | 66,3 s | 27 · 0,39 · 2,0 | 2,5 · 1 | F Dokumentacja wydarzenia na żywo |
| DZMlu9IMezW | 2026-06-05 | 396k | 28,0 s | 3 · 0,07 · 8,6 | 8,6 · 0 | H Autoreklama produktu |

Agregaty Tom: mediana długości rolki **54,6 s**, mediana ujęć **20,5**, mediana cięć/s **0,33**, mediana `med` **2,1 s**, mediana pierwszego ujęcia **4,8 s**.

### Krzysztof Persona (20 rolek, zakres wyświetleń 23,4 tys. – 131 tys.)

| Shortcode | Data | Views | Długość | Ujęć · s/c · med | 1u · C@3 | Typ (sekcja 2) |
|---|---|---|---|---|---|---|
| DRy9EzECJyo | 2025-12-03 | 131k | 45,5 s | 6 · 0,11 · 6,76 | 6,2 · 0 | I Sekret / mit branżowy |
| DRcdhO7iLH1 | 2025-11-24 | 75,6k | 51,3 s | 16 · 0,29 · 1,9 | 10,0 · 0 | J Showcase artystyczny |
| DciqFSpIGdH | 2026-08-27 | 47,4k | 14,6 s | 5 · 0,27 · 2,48 | 2,2 · 1 | E Demo porównawcze A/B/C |
| DDmyyxhoIr6 | 2024-12-15 | 47,1k | 73,8 s | 16 · 0,20 · 3,74 | 10,4 · 0 | I Sekret / mit branżowy |
| DUqhZPyiAfv | 2026-02-12 | 44,3k | 93,0 s | 2 · 0,01 · 46,48 | 3,8 · 0 | K Tutorial techniczny long-form |
| DeRLY1JI6wN | 2026-10-09 | 42,8k | 26,1 s | 1 · 0,0 · 26,12 | 26,1 · 0 | E Demo porównawcze A/B/C |
| DeCb6MEILQG | 2026-10-03 | 41,8k | 64,6 s | 3 · 0,03 · 12,72 | 12,7 · 0 | C Osobista historia / milestone |
| DVbuu1DCDex | 2026-03-03 | 40,4k | 54,3 s | 2 · 0,02 · 27,16 | 50,7 · 0 | K Tutorial techniczny long-form |
| DFdRnxcIoYL | 2025-01-30 | 40,4k | 43,0 s | 3 · 0,05 · 16,0 | 7,4 · 0 | H Autoreklama produktu |
| DYY7n_TMuCy | 2026-05-15 | 38,4k | 47,8 s | 15 · 0,29 · 2,92 | 4,3 · 0 | K Tutorial techniczny long-form |
| DXwq4lKIjEg | 2026-04-30 | 38,1k | 61,2 s | 6 · 0,08 · 8,82 | 7,6 · 0 | H Autoreklama produktu |
| Dcn7A6GIM13 | 2026-08-29 | 36,1k | 15,2 s | 4 · 0,20 · 2,68 | 2,5 · 1 | E Demo porównawcze A/B/C |
| DblHvvhopTs | 2026-08-03 | 35,0k | 26,7 s | 3 · 0,07 · 6,62 | 17,0 · 0 | J Showcase artystyczny |
| DTH8-I8CNRR | 2026-01-05 | 32,1k | 96,8 s | 1 · 0,0 · 96,8 | 96,8 · 0 | D Manifest / opinia |
| DdOGUO4IGGe | 2026-09-13 | 31,7k | 59,5 s | 14 · 0,22 · 4,38 | 4,2 · 0 | H Autoreklama produktu |
| DVdt0kUiN60 | 2026-03-04 | 28,3k | 44,5 s | 5 · 0,09 · 7,88 | 3,2 · 0 | D Manifest / opinia |
| DWW-iieCD_R | 2026-03-26 | 26,8k | 29,3 s | 17 · 0,55 · 1,36 | 2,2 · 1 | H Autoreklama produktu |
| DYUvvw6Int0 | 2026-05-14 | 25,3k | 28,0 s | 1 · 0,0 · 28,04 | 28,0 · 0 | D Manifest / opinia (bez dźwięku) |
| DTxIoQUCKpa | 2026-01-21 | 23,7k | 66,5 s | 13 · 0,18 · 2,04 | 8,3 · 0 | K Tutorial techniczny long-form |
| DSS18YniIsV | 2025-12-15 | 23,4k | 46,7 s | 23 · 0,47 · 1,4 | 0,7 · 3 | J Showcase artystyczny |

Agregaty Persona: mediana długości rolki **45,9 s**, mediana ujęć **5,5**, mediana cięć/s **0,15**, mediana `med` **6,7 s**, mediana pierwszego ujęcia **7,5 s**.

> **Wniosek z sekcji 1 (do bota):** Tom cięcie średnie co ~2 s, krótsze ujęcia, więcej mikro-planów. Persona cięcie średnie co ~6,7 s, dłuższe ujęcia tutorialowe, często jeden plan na całą rolkę. **Nie powielaj ślepo tempa Toma na rolce eksperckiej, ani pacingu Persony na rolce lifestylowej.**

## 2. Schematy (jedenaście typów)

Każdy schemat ma: typową długość, tempo, oś czasu z blokami HOOK → INTRYGA → POINTA → CTA, typowy hook i CTA, przykłady z korpusu i techniki wpływu, które pasują (numery kart z `socjotechnika.md`).

### Schemat A — Fotobitwa / sesja fotograficzna *(seria Toma)*

- **n = 8 rolek Toma** (DeH2-F1M8lk, DFOMD0FtRnK, DIhGqmbxHqq, DO_K6igjD-A, DEN6dc6tJdO, DbNWH9cMa0Y, DKxHBVvt4r9, DfpntEVNzjw)
- **Długość:** 26–72 s (mediana ~55 s). **Tempo:** 20–32 ujęć, 0,3–0,5 cięć/s, mediana ujęcia 1,1–3,7 s. **1u:** 2,3–8,4 s.
- **Oś czasu:** HOOK 0–3 s („Kto zrobi lepsze zdjęcie, wygrywa”) → SETUP 3–8 s (gdzie, z kim, jakie ograniczenia: minuty, aparaty, sprzęt) → EKSPLORACJA 8–40 s (sekwencje B-roll: kadrowanie, zmiany planu, reakcje modeli) → PODSUMOWANIE 40–55 s („mam to”, „nie udało się”) → CTA 55–65 s („zaobserwuj, bo jutro dwa niepodpisane zdjęcia i wielkie głosowanie”).
- **Hook:** zasada gry + stawka. Powtarzalne „Kto zrobi lepsze zdjęcie, wygrywa” (DIhGqmbxHqq, DKxHBVvt4r9, DbNWH9cMa0Y) tworzy serial format: widz wraca po kolejny odcinek.
- **CTA:** cliffhanger („jutro wrzucimy niepodpisane zdjęcia, głosujcie”) + „zaobserwuj”. CTA jest poleceniem obejrzenia **następnej** rolki, nie zapisem, nie DM.
- **Techniki wpływu (`socjotechnika.md`):** #46 pytania uruchamiające wyobraźnię (hook), #16 pytania zamknięte (mikrozgody w głosowaniu), #49 formuła oczekiwanie→rozbieg→sedno, #56 zobowiązanie i konsekwencja (głosowanie w jutrzejszej rolce), #60 pilność bez paniki („jutro”), #8 wstępne urabianie (zapowiedź).
- **Najlepszy przykład z korpusu:** DeH2-F1M8lk (827k views) — sesja autorska o Kindze Bańcie.

### Schemat B — Sponsorowana szybka reklama / lifestyle *(domena Toma)*

- **n = 3 rolki Toma** (DZpMklaMUyv Lays, DbbR8iWMKvu VW, DYhs56HMyfb VW).
- **Długość:** 27–53 s. **Tempo bardzo szybkie:** 21–38 ujęć, 0,5–1,36 cięć/s, mediana ujęcia 0,5–1,4 s (najkrótsze ujęcia w całym korpusie).
- **Oś czasu:** HOOK 0–2 s (najczęściej obraz + muzyka, bez słów) → USTAWIENIE 2–8 s („zamontowałem 7 kamer”, „nie powiedziałem o tym nikomu”) → MONTAŻOWA PODRÓŻ 8–40 s (szybkie cięcia na rytm muzyki, każda sekunda inny kadr/aparat/lokalizacja) → PUAN 40–50 s (produkt na pierwszym planie, slogan) → CTA miękkie w opisie („@vwpolska, 10k lajków a pozwolą mi…”).
- **Hook:** albo sam obraz (Lays — pełnoekranowy chwyt opakowania bez narracji), albo konkretna stawka („rolka może się skończyć na dwa sposoby, albo biedniejszy o parędziesiąt tysięcy, albo…”).
- **CTA:** zazwyczaj wezwanie do lajków/komentarzy (nie DM) **albo** zero CTA — bo marka już zyskała zasięg. Opis pod rolką ma hashtagi i mentionsy (my w CTC NIE kopiujemy tego — zasady CTC zabraniają hashtagów).
- **Techniki wpływu:** #47 sprzeczny bodziec Stroopa w montażu, #48 tempo mowy vs myślenia (gęsty, rytmiczny start), #44 historia z odwołaniem (drama „7 kamer”), #53 niedobór (produkt dostępny tylko w promocji), #62 malowanie obrazu słowami.
- **Uwaga etyczna:** reklama jest wyraźnie oznaczona (#reklama w opisie). W CTC trzymaj oznaczenie reklamy zgodne z UOKiK, bez chowania w hashtagach.

### Schemat C — Osobista historia / milestone *(wspólny, częściej Tom)*

- **n = 4 rolki** (Tom: DI813WeNIoh, DHjO9_ytdfw, DRr86REDBS8; Persona: DeCb6MEILQG „żona loading”).
- **Długość:** 35–77 s. **Tempo wolne u Persony (2–3 ujęcia), średnie u Toma (4–27 ujęć).** Mediana ujęcia 2–17 s.
- **Oś czasu:** HOOK 0–5 s (konkret: liczba, data, miejsce, osoba) → INTRYGA 5–15 s (otwarta pętla, zapowiedź konsekwencji) → ROZWINIĘCIE 15–50 s (sekwencja momentów: przygotowania, pierwsza reakcja, kulminacja) → PODSUMOWANIE / REFLEKSJA 50–75 s → CTA 60–77 s (zazwyczaj obserwacja profilu, zapowiedź drugiej rolki).
- **Hook:** sprawdzony schemat „konkretna liczba / specyficzne miejsce”. Przykłady: „Kupiłem swój wymarzony samochód za pół miliona złotych i nie powiedziałem o tym nikomu” (DI813WeNIoh), „Ja jestem Tom i za dwa tygodnie lecę na Mount Everest” (DHjO9_ytdfw), „Nasz ślub nie ślubnął, akurat mogła świetnie, w końcu ślub ma się tylko raz w życiu” (DRr86REDBS8).
- **CTA:** „A jeśli chcesz zobaczyć efekt, obejrzyj drugą rolkę, którą właśnie wrzuciłem” (DI813WeNIoh). Zasada: CTA domyka pętlę z hooka.
- **Techniki wpływu:** #44 historia z odwołaniem, #42 presupozycja („mój wymarzony samochód” → zakładam, że masz wymarzony), #8 wstępne urabianie, #35 widz w centrum (opowiadam, ale pokazuję, co ciebie dotyczy), #56 zobowiązanie i konsekwencja (otwarta pętla musi zostać zamknięta), #12 odsłonięcie się pierwszy.
- **Najlepszy przykład:** DI813WeNIoh (1,6M views) — „kupiłem auto za 500k zł”, 76,8 s, pętla domknięta w drugiej rolce.

### Schemat D — Manifest / opinia *(wspólny, różne tempo)*

- **n = 5 rolek** (Tom: DbgYwfTo6fG anti-alcohol; Persona: DTH8-I8CNRR autentyczność, DVdt0kUiN60 „hooki nie działają”, DYUvvw6Int0 bez dźwięku, DRr86REDBS8 u Toma ociera się o manifest).
- **Długość:** 28–97 s. **Tempo bardzo wolne:** 1–11 ujęć, 0,0–0,17 cięć/s, mediana ujęcia 3,6–96,8 s. Często jedno ujęcie na całą rolkę.
- **Oś czasu:** HOOK 0–5 s (teza pod prąd) → OPIS SYTUACJI 5–30 s („ostatnio scrollowałem Instagrama…”, „reklama piwa to…”) → ARGUMENT 30–60 s (dlaczego ten sposób myślenia jest szkodliwy / nieprawdziwy) → MORAŁ 60–90 s → CTA miękkie lub brak (Persona: „zaobserwuj po więcej”; Tom: „jeśli się zgadzasz, udostępnij”).
- **Hook:** teza „pod prąd” albo porównanie pozornie niewspółmierne: „Mówisz najgorsza kreacja promująca toksynę? Myślisz perła” (DbgYwfTo6fG), „Hooki na Instagramie nie działają” (DVdt0kUiN60), „Walutą nie jest już tylko uwaga, walutą jest zaufanie” (DTH8-I8CNRR).
- **CTA:** często miękkie (udostępnij / zaobserwuj / komentarz dla dyskusji) — bo rolka ma budować zaufanie, nie sprzedawać.
- **Techniki wpływu:** #11 korekta mitu (prowokacja do poprawiania), #45 przekora i zaprzeczenia, #28 słowa z ładunkiem (toksyna, perła), #62 malowanie obrazu słowami, #69 transformacja ramy (zmiana przekonania), #37 empatia bez wyższości, #81 panowanie nad emocjami.
- **Najlepszy przykład:** DbgYwfTo6fG (946k views, 33k polubień) — statyczny jeden kadr, kontrapunkt słowno-obrazowy („Mówisz / Myślisz / Ja widzę”).

### Schemat E — Demo porównawcze „A vs B vs C” *(domena Persony)*

- **n = 3 rolki Persony** (DciqFSpIGdH, DeRLY1JI6wN napisy po poziomach, Dcn7A6GIM13 kolor po poziomach).
- **Długość:** 14–26 s (najkrótsze rolki Persony — gęsty, zjadliwy format). **Tempo zmienne:** 1–5 ujęć, 0,0–0,27 cięć/s. Czasem całość w jednym ujęciu z napisami.
- **Oś czasu:** HOOK 0–3 s („Tak wygląda X początkującego…”) → PORÓWNANIE 3–20 s (2–4 warianty: początkujący, średni, zaawansowany, full pro) → CTA 20–26 s („Daj znać, który podobał się najbardziej, zaobserwuj, żeby tworzyć lepsze rolki”).
- **Hook:** schemat „Tak wygląda…” powtórzone 3–4 razy. Widz widzi różnicę momentalnie. Zero ozdobników.
- **CTA:** stały paradygmat Persony — „skomentuj / zaobserwuj / zapisz”. W rolkach produktowych (schemat H) CTA = „skomentuj PRESETY, a wyślę link”.
- **Techniki wpływu:** #47 sprzeczny bodziec (ta sama rolka pokazana 4 razy inaczej), #28 słowa z ładunkiem (negatywne na poziomie początkującym, pozytywne na pro), #60 pilność bez paniki (niejawna: „nie bądź początkujący”), #18 lejek rozmowy (od wąskiego do szerokiego), #35 widz w centrum.
- **Najlepszy przykład:** DciqFSpIGdH (47,4k views, 14,6 s) — czterostopniowe porównanie montażu rolki.

### Schemat F — Dokumentacja wydarzenia na żywo *(domena Toma)*

- **n = 2 rolki Toma** (DJOytJcIQXT Wings for Life, DSDlqr0jDll maraton Michała Wrzoska).
- **Długość:** 25–66 s. **Tempo:** od 1 długiego ujęcia selfie (bieg) po 27 ujęć (z kamery towarzyszącej + B-roll). Mediana ujęcia 2,0–25,2 s.
- **Oś czasu:** HOOK 0–3 s (wydarzenie, skala, stawka: „8 tysięcy osób za mną!”, „Michał złamie 3h czy my nagramy maraton bez problemów”) → WYDARZENIE 3–55 s (B-roll z kamer nabiegowych, reakcje, liczby) → EMOCJA / WYNIK 55–66 s („gratulacje dla Michała”, „ogromne”) → CTA opis.
- **Hook:** liczba + zagadnienie binarne („udało się, czy nie?”).
- **CTA:** w opisie (link w bio), rzadko wprost.
- **Techniki wpływu:** #46 pytanie uruchamiające wyobraźnię, #49 formuła oczekiwanie→rozbieg→sedno, #59 społeczny dowód słuszności (tłum biegaczy), #65 cechowanie ramy przez powtarzanie.

### Schemat G — Mikro-skit / muzyczny mem *(rzadki, skuteczny)*

- **n = 1 rolka Toma** (DFQtrwJN93a, 6,9 s, tylko fragment piosenki „Darling won't you take me home”, 492k views).
- **Długość:** 5–10 s. **Tempo:** 4–6 ujęć na 7 s = szybkie przełączenia bez narracji.
- **Oś czasu:** HOOK = cała rolka. Brak INTRYGI / POINTY / CTA.
- **Hook:** znana linia piosenki + miejsce albo osoba budząca nostalgię. Rolka jest obrazem ilustrowanym dźwiękiem.
- **Techniki wpływu:** #71 warunkowanie emocjonalne (sygnał marki: znana melodia), #63 słowa-wyzwalacze ramy, #38 ciekawość zamiast oceniania.
- **Zastosowanie w CTC:** zapamiętywalne vignette przy ważnych momentach klienta (otwarcie, rocznica, zmiana). Rzadko, mocno.

### Schemat H — Autoreklama produktu *(wspólny, u obu)*

- **n = 6 rolek** (Tom: DI6tYEOsPTn kurs rolek, DZMlu9IMezW re-promocja kursu; Persona: DFdRnxcIoYL presety 1.0, DXwq4lKIjEg presety 2.0, DWW-iieCD_R presety, DdOGUO4IGGe kurs).
- **Długość:** 28–61 s. **Tempo mieszane:** 3–28 ujęć, 0,05–0,55 cięć/s.
- **Oś czasu:** HOOK 0–7 s (pokaz tego, czego widz nie potrafi, albo „pytacie mnie często o…”) → PROBLEM 7–20 s (co boli, ile zajmowało wcześniej) → ROZWIĄZANIE 20–45 s (demonstracja produktu) → CTA 45–60 s („skomentuj PRESETY, wyślę link”).
- **Hook:** bezpośrednie „Chcesz mieć X? Pokażę Ci jak” albo FOMO „Pytaliście mnie bardzo często…”.
- **CTA:** jedno słowo w komentarzu → DM z linkiem. **Uwaga:** zasada CTC zabrania „napisz w komentarzu”, chyba że karta klienta pozwala. Dla twórcy własnego produktu to naturalne; dla klienta CTC domyślnie przepisujemy to na „kliknij link w bio” albo „wyślij DM ze słowem”.
- **Techniki wpływu:** #41 najpierw daj (demo wartości przed sprzedażą), #50 wzajemność, #11 korekta mitu („pewnie myślisz, że to trudne”), #53 niedobór (cena promocyjna), #56 zaangażowanie i konsekwencja (małe „tak” w komentarzu → DM → zakup), #74 problem → rozwiązanie.
- **Najlepszy przykład:** DI6tYEOsPTn (438k views, 2 839 komentarzy) — „Mam 24 lata i w tym miesiącu zrobiłem 55 520 zł” (osobista liczba → kurs rolek).

### Schemat I — Sekret / mit branżowy *(domena Persony)*

- **n = 2 rolki Persony** (DRy9EzECJyo i DDmyyxhoIr6 — dokładnie ten sam temat „Apple ProRes Log na iPhone”, dwie wersje w odstępie roku).
- **Długość:** 45–74 s. **Tempo wolne:** 6–16 ujęć, 0,11–0,2 cięć/s.
- **Oś czasu:** HOOK 0–6 s („iPhone wcale nie nagrywają najlepiej, chyba że używasz tej jednej sekretnej funkcji”) → DOWÓD 6–20 s (przykłady „obrazków za 1M$”) → UJAWNIENIE SEKRETU 20–50 s (co to jest, jak włączyć) → PRAKTYKA / POST-PROD 50–74 s → CTA miękkie (zazwyczaj zapisanie / obserwacja).
- **Hook:** teza pod prąd + obietnica ujawnienia („chyba że znasz tę jedną sekretną funkcję”).
- **Techniki wpływu:** #11 korekta mitu (ten sam mechanizm co Schemat D, ale z pointą techniczną), #54 rzadkość informacji („tego zwykle nie mówimy”), #55 autorytet (ja to robię zawodowo), #44 historia z odwołaniem, #42 presupozycja.
- **Obserwacja:** Persona z powodzeniem ZRECYKLOWAŁ swój hit z 2024-12-15 (DDmyyxhoIr6, 47,1k) jako nową rolkę DRy9EzECJyo rok później (2025-12-03, 131k). **Wniosek dla bota:** schematy I i H można przepisywać po 6–12 miesiącach z lepszą egzekucją; algorytm je karmi, bo widownia się odnawia.

### Schemat J — Showcase artystyczny *(domena Persony)*

- **n = 3 rolki Persony** (DRcdhO7iLH1 zimowy Kraków, DblHvvhopTs Spiderman credit, DSS18YniIsV hołd Nolanowi).
- **Długość:** 27–51 s. **Tempo mieszane:** 3–23 ujęć, 0,07–0,47 cięć/s.
- **Oś czasu:** HOOK 0–3 s (atmosfera + jedno zdanie zapowiedzi: „Pięknie, no po prostu pięknie”, „Przejechałem 8,5 tys. km dla jednego ujęcia”) → PODRÓŻ WIZUALNA 3–40 s (sekwencja kadrów, muzyka) → KONTEKST 40–50 s (dla zaawansowanych: dla kogo i po co).
- **Hook:** atmosfera + jedna emocja („piękno”, „nostalgia”, „obsesja na punkcie ujęcia Nolana”).
- **CTA:** brak albo miękkie w opisie. Celem jest zbudowanie wiarygodności jako filmowiec.
- **Techniki wpływu:** #71 warunkowanie emocjonalne, #72 kolor jako rama emocji, #55 autorytet (robię to profesjonalnie), #44 historia z odwołaniem, #12 odsłonięcie się pierwszy.
- **Najlepszy przykład:** DSS18YniIsV (23,4k, ale 23 ujęcia w 46,7 s — gęsty cinematic) — pastisz Jokera z „Mroczny Rycerz”.

### Schemat K — Tutorial techniczny long-form *(domena Persony)*

- **n = 4 rolki Persony** (DUqhZPyiAfv kolory w Premiere, DVbuu1DCDex equalizer dźwięku, DYY7n_TMuCy obiektywy anamorficzne, DTxIoQUCKpa papier do pieczenia jako dyfuzor).
- **Długość:** 48–93 s. **Tempo bardzo wolne:** 2–15 ujęć, 0,01–0,29 cięć/s. Mediana ujęcia 2,0–46,5 s (często pojedyncze dłuższe bloki + wrzutka demo).
- **Oś czasu:** HOOK 0–5 s („Pytacie mnie często, jak…”, „Chcesz mieć taki dźwięk, oglądaj dalej”) → POKAZANIE PROBLEMU 5–15 s (surowy materiał, co jest nie tak) → KROKI 15–70 s (konkretny workflow: krok 1, 2, 3) → WYNIK / PODSUMOWANIE 70–90 s → CTA miękkie („zaobserwuj po więcej”).
- **Hook:** adresowany do konkretnej frustracji („papier do pieczenia i ładny kadr” — dziwne połączenie, które budzi ciekawość).
- **CTA:** łagodne „obserwuj” albo słowo-klucz w komentarzu.
- **Techniki wpływu:** #13 założenie wspólnej wiedzy (mówię jak do filmowca), #41 najpierw daj (konkretna wiedza za darmo), #50 wzajemność, #35 widz w centrum (odpowiadam na konkretne pytanie), #18 lejek rozmowy, #42 presupozycja.
- **Zastosowanie w CTC:** nasz podstawowy typ dla klientów eksperckich. Jedno ujęcie, dłuższe, zaufanie zamiast tempa.

## 3. Stałe elementy, które się powtarzają

### 3.1 Porównanie: Tom Pietrzyk × Krzysztof Persona

| Element | Pietrzyk | Persona | Wniosek dla bota |
|---|---|---|---|
| Długość (mediana) | **54,6 s** | **45,9 s** | Domyślny zakres **45–65 s**. Pod 30 s tylko dla schematów E (demo A/B/C) i G (muzyczny skit). |
| Tempo cięć (mediana cięć/s) | **0,33** = cięcie co ~3 s | **0,15** = cięcie co ~7 s | Dla rolki eksperckiej/edukacyjnej (klient CTC) zacznij od **1 cięcie co 5–7 s**. Dla rolki lifestyle/sponsorowanej 1 cięcie co 1,5–3 s. |
| Mediana długości ujęcia | **2,1 s** | **6,7 s** | Nie kopiuj szybkiego pacingu Toma w rolce, w której klient tłumaczy coś z głowy. Powolniejsze ujęcie lepiej buduje zaufanie. |
| Hook — długość 1. ujęcia | **4,8 s** | **7,5 s** | **Nie goń mitem „cięcie w pierwszej sekundzie”.** Obaj twórcy robią hook na jednym kadrze ≥3 s. Hook to konkret, nie montaż. |
| Hook — typ | liczba konkretna, binarna stawka, gra („Kto zrobi lepsze zdjęcie”) | teza „pod prąd”, pytanie dotykające frustracji, obietnica sekretu | Zawsze zaczynaj od KONKRETU: liczba, miejsce, zdanie-teza. Nigdy od „w dzisiejszych czasach”. |
| Re-hook (drugie zatrzymanie) | ~1/3 rolki: zwrot akcji / nowa stawka | ~1/3 rolki: najczęściej demonstracja (pierwszy raz widać wynik) | Zaplanuj re-hook w 1/3 długości. U eksperta = pierwszy raz pokazane rozwiązanie. |
| Tekst na ekranie | dynamiczne krótkie napisy (1–4 słowa), często jako puenta kadru | pełne zdania, często kinetyczne „Persona Presets”, hashtag poziom (schemat E) | Napis = **skrót głosu, nie kopia**. Max 4–5 słów na planszę. |
| Plany i ruch | mocno zmieszane: selfie, B-roll, zbliżenia, drony | gadająca głowa z jednego planu + wkłady demo | Wybierz dominujący plan na podstawie celu. Rolka zaufania = 1 plan. Rolka energii = 3–5 planów. |
| Muzyka | mocny podkład, często pierwszy plan dźwiękowy (schemat B, G) | podkład tylko jako tło, głos najważniejszy | Dla klienta eksperta trzymaj głos na pierwszym planie, muzyka pod -18 dB. |
| CTA — forma | „zaobserwuj, bo jutro…” (seria), link w bio, miękkie komentarze | „skomentuj PRESETY, wyślę link” (DM z linkiem), „zaobserwuj po więcej” | Jedno CTA, zgodne z kartą klienta. Dla produktu z linkiem = DM po słowie-kluczu, **jeśli karta klienta zezwala**. |
| Hashtagi | w opisie są, na ekranie bywają | w opisie są, na ekranie bywają | Zasada CTC: **zero hashtagów**. Nie kopiuj z twórców. |

### 3.2 Co się powtarza niezależnie od schematu (10 obserwacji)

1. **Konkret w hooku, zawsze.** 20/40 rolek zaczyna się liczbą, miejscem, imieniem lub precyzyjną obietnicą. Zero „w dzisiejszych czasach”.
2. **Pierwsze ujęcie nie musi być krótkie.** Mediana 4,8 s (Tom) i 7,5 s (Persona). Hook = konkret, nie montaż.
3. **CTA jest zapowiedzią następnego kroku, nie podsumowaniem.** „Jutro wrzucimy”, „wyślę link”, „obejrzyj drugą rolkę”.
4. **Opis pod rolką zaczyna się drugim hookiem** — zdanie emocjonalne lub prowokacja, nie streszczenie.
5. **Serial format wygrywa.** „Kto zrobi lepsze zdjęcie” (Tom) i „Tak wygląda…” (Persona) to formaty, do których widz wraca. Każda rolka = odcinek, nie monolog.
6. **Recykling tematu po 6–12 miesiącach działa.** Persona powtórzył „iPhone ProRes Log” rok później i zebrał 3× więcej wyświetleń.
7. **Pojedynczy dłuższy plan nie jest słabością.** Najdłuższe ujęcia (96,8 s Persony, 29,7 s Toma) nie przegrywają z rolkami szybko ciętymi, bo widz ogląda człowieka, nie montaż.
8. **Technika wpływu to dźwignia, nie dekoracja.** Każda analizowana rolka miała 3–6 technik w kluczowych blokach (HOOK + INTRYGA + POINTA + CTA), nie po jednej „tu i tam”.
9. **Dowód społeczny to efekt uboczny, nie hook.** Prawie żadna z 40 rolek nie zaczyna się „10 tysięcy osób już…” (wyjątek: relacja z wydarzenia, schemat F, gdzie tłum jest częścią akcji). Hook = osobisty konkret twórcy.
10. **Persona nigdy nie krzyczy, Tom nigdy nie wykłada.** Ton głosu i charyzma to pierwsza warstwa „kto to mówi” — narzucenie innemu klientowi tonu wzorcowego twórcy zabija spójność.

### 3.3 Spięcie bloków z `socjotechnika.md`

Które techniki pakować w który blok rolki. Lista zestawów do użycia w Trybie 1 (napisz scenariusz). Numery = `socjotechnika.md`, Część I i II.

| Blok | Pierwszy wybór (uniwersalne) | Rozszerzenia dla schematu |
|---|---|---|
| **HOOK** (0–3 s) | **#11** korekta mitu · **#46** pytanie uruchamiające wyobraźnię · **#47** sprzeczny bodziec Stroopa · **#44** historia z odwołaniem (środek historii) · **#42** presupozycja | A, F: #46 + #16 pytania zamknięte (głosowanie jutro). B: #47 + #48 tempo mowy. C: #44 + #8 wstępne urabianie. D: #11 + #45 przekora. E: #47 + #28 słowa z ładunkiem. H: #11 + #50 wzajemność. I: #11 + #54 rzadkość informacji. J: #71 warunkowanie emocjonalne. K: #42 + #13 założenie wspólnej wiedzy. |
| **INTRYGA** (2–10 s albo po hooku, pierwsza 1/3 rolki) | **#18** lejek rozmowy · **#49** formuła oczekiwanie→rozbieg→sedno · **#8** wstępne urabianie · **#35** widz w centrum · **#54** rzadkość informacji | A: #16 mikrozgody. C: #44 drugi odsłonięcie się. D: #69 transformacja ramy. E: #62 malowanie obrazu. H: #74 problem → rozwiązanie. I: #54 rzadkość + #55 autorytet. K: #41 najpierw daj. |
| **POINTA** (środkowe 1/3–2/3 rolki, 10–50 s) | **#41** najpierw daj · **#50** wzajemność · **#62** malowanie obrazu słowami · **#28** słowa z ładunkiem · **#13** założenie wspólnej wiedzy | A: #60 pilność bez paniki (jutro głosowanie). B: #53 niedobór. C: #42 presupozycja. D: #69 transformacja ramy + #81 panowanie nad emocjami. E: #47 Stroop (powtórka różnic). H: #74 problem → rozwiązanie + #50 wzajemność. I: #55 autorytet + #44 historia. J: #72 kolor jako rama emocji. K: #18 lejek + #35 widz w centrum. |
| **CTA** (ostatnie 3–5 s) | **#14** pytania otwarte w CTA · **#56** zobowiązanie i konsekwencja (małe „tak” najpierw) · **#60** pilność bez paniki · **#74** problem → rozwiązanie · **#29** pewne stwierdzenie zamiast prośby | A: #56 + #16 (głosuj jutro). B: #50 miękkie, czasem brak. C: #56 (obejrzyj drugą rolkę). D: brak albo #14 pytanie otwarte. E: #16 + #29 („zaobserwuj, żeby tworzyć lepsze rolki”). H: #56 + #53 niedobór (słowo klucz → DM → zakup). I: #14. J: brak lub w opisie. K: #29 miękkie. |

**Reguła dobierania:** jedna mocna technika na blok, nie więcej. Pakowanie 4 technik w hook zabija konkret.

**Granice (obowiązkowe, z `socjotechnika.md` i `SKILL.md`):**
- Nie zmyślaj liczb, opinii klientów, badań, dowodu społecznego, limitów czasowych ani autorytetów.
- Nie strasz bez rozwiązania, nie celuj w osoby wrażliwe.
- Oznaczaj reklamę zgodnie z UOKiK (nie chowaj w hashtagach).
- #11 korekta mitu NIE MOŻE być clickbaitem — teza musi być poprawiona tym, co rolka naprawdę dowozi.
- #54 rzadkość informacji („tego zwykle nie mówimy”) może być użyte TYLKO wtedy, gdy informacja faktycznie nie jest pospolita.
- #56 zobowiązanie i konsekwencja (słowo-klucz w komentarzu) wymaga wprost zgody w karcie klienta, inaczej CTC domyślnie używa „DM” albo „link w bio”.

## 4. Szkielet roboczy (fallback)

Uniwersalna konstrukcja rolki eksperckiej 25–45 s. Używaj, gdy żaden ze schematów A–K nie pasuje do briefu lub gdy klient nie ma specyficznej persony:

Szkielet CTC dla rolki rozmownej: **HOOK → INTRYGA → POINTA → CTA**.

| Blok | Czas | Cel | Montaż |
|---|---|---|---|
| HOOK | 0–3 s | zatrzymać kciuk: przerwanie wzorca, konkretna obietnica lub teza „pod prąd” | pierwsze ujęcie 3–6 s (konkret, nie montaż), tekst na ekranie = skrót hooka |
| INTRYGA | 3–10 s | „to dotyczy ciebie” + otwarta pętla: pytanie, które musi zostać domknięte | 1–3 ujęcia, zbliżenie, zmiana planu przy pętli |
| POINTA | 10–30 s | domknięcie pętli: 1–3 konkrety, historia, demonstracja, dowód (liczba, przed/po) | cięcie co 2–5 s (rolka ekspercka), 1,5–3 s (rolka lifestyle), B-roll |
| CTA | ostatnie 3–5 s | jedna prosta akcja zgodna z zasadami klienta | tekst na ekranie + mowa |

**Dobór tempa:** pozycja klienta (ekspert vs lifestyle vs produkt) decyduje o pacingu, nie styl wzorcowego twórcy.


