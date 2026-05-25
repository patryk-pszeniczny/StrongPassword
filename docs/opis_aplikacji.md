# Opis aplikacji Password Security Lab

Ten dokument opisuje zawartość każdej zakładki aplikacji, znaczenie elementów interfejsu oraz typy wykresów użytych w projekcie.

## Cel aplikacji

Password Security Lab to desktopowa aplikacja edukacyjna do analizy siły haseł. Program nie łamie haseł i nie wykonuje żadnych realnych ataków. Jego zadaniem jest pokazanie, jak długość hasła, zestaw użytych znaków, entropia i popularne wzorce wpływają na bezpieczeństwo.

Aplikacja pozwala:

- analizować pojedyncze hasło,
- generować silne hasła,
- porównywać przykładowe hasła,
- szacować czas łamania metodą brute force,
- oglądać wykresy pokazujące wpływ długości i entropii na bezpieczeństwo.

## Lewy panel ustawień

Lewy panel służy do nawigacji i ustawień symulacji.

### Zakładki

W panelu znajdują się przyciski prowadzące do widoków:

- `Panel główny`,
- `Analiza hasła`,
- `Generator hasła`,
- `Porównanie haseł`,
- `Wykresy`,
- `O projekcie`.

### Szybkość ataku

Ustawienie `Szybkość ataku` określa, ile prób odgadnięcia hasła na sekundę zakładamy w symulacji brute force.

Dostępne wartości:

- `1 000 000 prób/s`,
- `1 000 000 000 prób/s`,
- `100 000 000 000 prób/s`,
- `Własna wartość`.

Im większa szybkość ataku, tym krótszy szacowany czas złamania hasła. To ustawienie wpływa na wyniki czasu w tabelach i na wykresach.

### Własna wartość

Pole `Własna wartość` pozwala wpisać własną liczbę prób na sekundę. Jest używane tylko wtedy, gdy w polu szybkości ataku wybrano `Własna wartość`.

### Format czasu

Pole `Format czasu` określa sposób prezentowania wyniku czasu.

Dostępne tryby:

- `automatycznie`,
- `sekundy`,
- `minuty`,
- `godziny`,
- `dni`,
- `lata`.

Tryb `automatycznie` dobiera jednostkę tak, aby wynik był czytelny, np. `< 1 sekunda`, `42 dni`, `8.5 lat`, `1.2 mln lat`.

## Zakładka: Panel główny

`Panel główny` pokazuje szybkie podsumowanie projektu i najważniejsze wyniki.

### Karty informacyjne

Na górze widoku znajdują się cztery karty:

- `Przykładowe hasła` - liczba haseł użytych w demonstracyjnej tabeli porównawczej.
- `Najkrótszy czas` - najkrótszy szacowany czas złamania spośród przykładowych haseł.
- `Najdłuższy czas` - najdłuższy szacowany czas złamania spośród przykładowych haseł.
- `Minimum` - rekomendowana długość hasła, czyli `16+ znaków`.

### Przykładowe silne hasło

Niżej znajduje się karta z losowo wygenerowanym silnym hasłem. Hasło jest tworzone lokalnie przy użyciu modułu `secrets`, czyli bez użycia zwykłego modułu `random`.

### Wykres 1: Entropia haseł

Typ wykresu: **poziomy wykres słupkowy**.

Wykres pokazuje entropię przykładowych haseł w bitach. Każdy słupek odpowiada jednemu hasłu demonstracyjnemu.

Co przedstawia:

- im dłuższy słupek, tym większa entropia,
- większa entropia oznacza większą nieprzewidywalność hasła,
- hasła krótkie i popularne mają niską entropię,
- hasła długie i losowe mają wysoką entropię.

Na wykresie znajdują się linie referencyjne:

- `30 bitów` - hasła słabe,
- `50 bitów` - hasła średnie,
- `80 bitów` - hasła bardzo silne.

### Wykres 2: Długość a czas łamania

Typ wykresu: **wykres liniowy z wypełnieniem, skala logarytmiczna**.

Wykres pokazuje, jak rośnie czas łamania hasła wraz ze wzrostem długości. Zakładany alfabet ma 94 znaki, czyli zawiera małe litery, duże litery, cyfry i znaki specjalne.

Co przedstawia:

- oś X pokazuje długość hasła,
- oś Y pokazuje szacowany czas łamania w latach,
- skala Y jest logarytmiczna, ponieważ wartości rosną bardzo szybko,
- każdy dodatkowy znak znacząco zwiększa liczbę możliwych kombinacji.

Wersja tego wykresu w `Panelu głównym` jest uproszczona, aby była czytelna w małym panelu.

## Zakładka: Analiza hasła

Zakładka `Analiza hasła` służy do sprawdzenia jednego hasła wpisanego przez użytkownika.

### Przyciski przykładów

Na górze są trzy szybkie przykłady:

- `123456` - przykład bardzo słabego hasła,
- `Kasia2024` - przykład hasła średniego, zawierającego imię i rok,
- `xQ9!vP2#Lm8@` - przykład hasła silnego.

Kliknięcie przycisku automatycznie wpisuje dane hasło do pola analizy.

### Pole wpisywania hasła

Pole pozwala wpisać hasło do analizy. Hasło jest analizowane lokalnie w pamięci programu i nie jest zapisywane do pliku.

### Wynik siły hasła

Aplikacja pokazuje:

- etykietę siły hasła: `Słabe`, `Średnie`, `Silne`, `Bardzo silne`,
- pasek postępu z oceną 0-100,
- dokładną liczbę punktów.

### Metryki hasła

Widok zawiera cztery karty:

- `Długość` - liczba znaków w haśle.
- `Alfabet` - szacowany rozmiar zestawu znaków.
- `Entropia` - liczba bitów entropii.
- `Kombinacje` - liczba możliwych kombinacji dla danego alfabetu i długości.

### Czas łamania

Pokazywane są dwa czasy:

- `Średni czas` - zakłada, że poprawne hasło zostanie znalezione mniej więcej w połowie przestrzeni kombinacji.
- `Maksymalny czas` - zakłada najgorszy przypadek, czyli sprawdzenie całej przestrzeni kombinacji.

### Interpretacja

Aplikacja wyświetla krótki opis wyniku, np. czy hasło jest słabe, średnie, silne lub bardzo silne. Interpretacja tłumaczy, dlaczego wynik jest taki, a nie inny.

### Ostrzeżenia

W tej sekcji pojawiają się problemy wykryte w haśle, np.:

- zbyt krótka długość,
- tylko cyfry,
- tylko litery,
- popularny wzorzec,
- rok w haśle,
- powtarzalne znaki,
- układ typu imię + rok.

### Sugestie

Sekcja pokazuje propozycje poprawy hasła, np.:

- zwiększenie długości,
- dodanie cyfr,
- dodanie dużych liter,
- dodanie znaków specjalnych,
- unikanie popularnych fraz,
- unikanie dat i lat,
- użycie menedżera haseł.

## Zakładka: Generator hasła

Zakładka `Generator hasła` służy do tworzenia losowych silnych haseł.

### Ustawienia generatora

Dostępne opcje:

- `Długość hasła` - liczba znaków w haśle, od 4 do 64.
- `Liczba haseł` - ile haseł ma zostać wygenerowanych.
- `Wyklucz podobne znaki` - usuwa z alfabetu znaki łatwe do pomylenia, np. `O`, `0`, `l`, `1`, `I`.
- `Małe litery` - użycie znaków `a-z`.
- `Duże litery` - użycie znaków `A-Z`.
- `Cyfry` - użycie znaków `0-9`.
- `Znaki specjalne` - użycie symboli, np. `!`, `@`, `#`, `$`.

Generator wymaga wybrania przynajmniej jednej kategorii znaków.

### Wynik generatora

Po kliknięciu `Generuj hasła` aplikacja pokazuje:

- listę wygenerowanych haseł,
- tabelę z analizą każdego wygenerowanego hasła.

Tabela zawiera:

- hasło,
- długość,
- rozmiar alfabetu,
- entropię,
- ocenę,
- poziom siły.

## Zakładka: Porównanie haseł

Zakładka `Porównanie haseł` pokazuje tabelę z przykładowymi hasłami demonstracyjnymi.

Lista haseł obejmuje między innymi:

- `123456`,
- `password`,
- `qwerty123`,
- `student123`,
- `Kasia2024`,
- `Admin2024!`,
- `xQ9!vP2#Lm8@`,
- `vR8#kL2!zP9$qW4@`.

Tabela pokazuje:

- hasło,
- długość,
- rozmiar alfabetu,
- liczbę kombinacji,
- entropię,
- ocenę,
- poziom siły,
- czas łamania przy `1 mln prób/s`,
- czas łamania przy `1 mld prób/s`,
- czas łamania przy `100 mld prób/s`.

Ten widok dobrze nadaje się do pokazania różnic między hasłami słabymi, średnimi i silnymi.

## Zakładka: Wykresy

Zakładka `Wykresy` zawiera większe wersje wykresów. Są one dokładniejsze niż wykresy w panelu głównym i przeznaczone do prezentacji wyników.

### Wykres: Długość vs kombinacje

Typ wykresu: **wykres liniowy, skala logarytmiczna**.

Wykres pokazuje, jak liczba możliwych kombinacji rośnie wraz z długością hasła.

Serie na wykresie:

- tylko cyfry,
- małe litery,
- małe + duże litery,
- litery + cyfry,
- litery + cyfry + symbole.

Co przedstawia:

- hasła z większym alfabetem mają więcej kombinacji,
- dłuższe hasła rosną wykładniczo,
- różnica między hasłem 8-znakowym a 16-znakowym jest ogromna.

### Wykres: Czas łamania haseł

Typ wykresu: **wykres słupkowy, skala logarytmiczna**.

Wykres porównuje maksymalny czas łamania przykładowych haseł przy aktualnie ustawionej szybkości ataku.

Co przedstawia:

- hasła słabe mają bardzo krótkie czasy,
- hasła silne mają czasy znacznie dłuższe,
- skala logarytmiczna pozwala pokazać bardzo małe i bardzo duże wartości na jednym wykresie.

### Wykres: Entropia haseł

Typ wykresu: **wykres słupkowy**.

Wykres pokazuje entropię przykładowych haseł.

Linie referencyjne:

- `30 bitów` - hasła słabe,
- `50 bitów` - hasła średnie,
- `80 bitów` - hasła bardzo silne.

Co przedstawia:

- hasła krótkie i przewidywalne mają mało bitów entropii,
- hasła dłuższe i losowe mają wyższą entropię,
- entropia pomaga porównać hasła w sposób matematyczny.

### Wykres: Długość vs czas

Typ wykresu: **wykres liniowy z wypełnieniem, skala logarytmiczna**.

Wykres pokazuje, jak długość hasła wpływa na czas łamania przy alfabecie 94 znaków.

Co przedstawia:

- każdy dodatkowy znak zwiększa liczbę kombinacji,
- długie hasła są znacznie odporniejsze na brute force,
- długość hasła często ma większe znaczenie niż samo dodanie jednego symbolu do krótkiego hasła.

## Zakładka: O projekcie

Zakładka `O projekcie` zawiera opis edukacyjny.

Wyjaśnia:

- cel aplikacji,
- czym jest silne hasło,
- czym jest brute force,
- czym jest atak słownikowy,
- czym jest entropia,
- jakie wzory są używane w aplikacji,
- jakie są dobre praktyki,
- jakie są ograniczenia modelu.

Najważniejsze wzory:

```text
entropy = length * log2(charset_size)
combinations = charset_size ^ password_length
time = combinations / guesses_per_second
```

## Podsumowanie

Aplikacja pokazuje, że:

- krótkie hasła są słabe nawet wtedy, gdy zawierają proste zamiany znaków,
- długość hasła bardzo mocno zwiększa bezpieczeństwo,
- losowo generowane hasła są trudniejsze do przewidzenia,
- skala logarytmiczna jest potrzebna, bo liczba kombinacji rośnie bardzo szybko,
- analiza haseł w aplikacji ma charakter edukacyjny i demonstracyjny.

