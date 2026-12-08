# Prompt dla Claude na Macu: pobranie i rozbiór rolek

Wklej poniższy tekst w sesji Claude Code albo w aplikacji Claude z włączonym „Claude in Chrome” na swoim komputerze.

---

Pobierz rolki do analizy dla bota „scenarzysta-c2c”.

1. W moim Chrome (jestem zalogowany na Instagramie) otwórz:
   - https://www.instagram.com/tom_pietrzyk/reels/
   - https://www.instagram.com/krzysztof_persona/reels/
   Przewiń każdy profil i zbierz linki do 20 rolek z największą liczbą wyświetleń z ostatnich 12 miesięcy. Dla każdej zapisz: link, datę, liczbę wyświetleń, polubień i komentarzy oraz pełny opis.
   Zapisz to jako `~/Desktop/rolki/<twórca>/lista.csv` (kolumny: link;data;wyswietlenia;polubienia;komentarze;opis).
2. Pobierz te rolki:
   `pip3 install -U yt-dlp` (jeśli trzeba), potem dla każdego linku:
   `yt-dlp --cookies-from-browser chrome -o "~/Desktop/rolki/<twórca>/%(upload_date)s_%(id)s.%(ext)s" "<link>"`
   Pobieraj powoli (jedna rolka naraz, kilka sekund przerwy), tylko te 2 × 20 rolek.
3. Pobierz z repozytorium `matky777-sys/claude-test` (gałąź `claude/friendly-einstein-9nqjgq`) plik `narzedzia/analizuj_rolke.py` i uruchom:
   `pip3 install faster-whisper`
   `python3 analizuj_rolke.py ~/Desktop/rolki/tom_pietrzyk ~/Desktop/rolki/analizy/tom_pietrzyk`
   `python3 analizuj_rolke.py ~/Desktop/rolki/krzysztof_persona ~/Desktop/rolki/analizy/krzysztof_persona`
4. Spakuj `~/Desktop/rolki/analizy` i oba pliki `lista.csv` do `~/Desktop/rolki-analizy.zip` (bez plików wideo). Ten plik wgram do sesji w chmurze, która zrobi wzorce.

Materiały służą tylko do wewnętrznej analizy konstrukcji rolek. Nie publikuj ich i nie kopiuj tekstów twórców do naszych scenariuszy.
