# Plan prezentacji: Password Security Lab

## Slajd 1: Tytuł

Temat: Bezpieczeństwo haseł oraz implementacja generatora i analizatora siły haseł w Pythonie. Autorzy, kierunek, semestr.

## Slajd 2: Cel projektu

Pokazanie, jak działa ocena siły hasła oraz jak można oszacować odporność hasła na brute force.

## Slajd 3: Problem słabych haseł

Przykłady: `123456`, `qwerty`, `password`, `student123`. Krótkie i przewidywalne hasła są szybkie do sprawdzenia.

## Slajd 4: Czym jest silne hasło?

Długość, różnorodność znaków, brak słów słownikowych, brak danych osobowych, brak dat.

## Slajd 5: Najczęstsze błędy użytkowników

Powtarzanie haseł, krótkie hasła, daty, imiona, proste wzorce i zapisywanie haseł w plikach tekstowych.

## Slajd 6: Rodzaje ataków na hasła

Brute force, atak słownikowy, credential stuffing, phishing.

## Slajd 7: Brute force

Opis metody: sprawdzanie kolejnych kombinacji. Ograniczenia: liczba kombinacji rośnie wykładniczo wraz z długością hasła.

## Slajd 8: Entropia hasła

Wzór:

```text
entropy = length * log2(charset_size)
```

Entropia pokazuje przybliżoną nieprzewidywalność hasła.

## Slajd 9: Liczba kombinacji

Wzór:

```text
combinations = charset_size ^ password_length
```

`123456` ma dużo mniejszą przestrzeń kombinacji niż hasło 12-16 znaków z różnymi typami znaków.

## Slajd 10: Założenia aplikacji

Desktopowe GUI, generator haseł, analizator siły hasła, szacowanie czasu łamania, wykresy Matplotlib i tabela porównawcza.

## Slajd 11: Architektura aplikacji

Moduły: `app.py`, `gui_app.py`, `password_generator.py`, `password_analyzer.py`, `crack_time_estimator.py`, `charts.py`, `sample_data.py`, `formatting.py`.

Podkreśl, że aplikacja działa jako zwykłe okno desktopowe, bez serwera webowego.

## Slajd 12: Generator haseł

Screenshot generatora i fragment kodu z `secrets.choice()`.

## Slajd 13: Analizator siły hasła

Screenshot analizatora oraz fragment kodu funkcji `analyze_password()`.

## Slajd 14: Dane testowe

Tabela porównawcza haseł słabych, średnich i silnych.

## Slajd 15: Wykres 1

Długość hasła vs liczba kombinacji. Skala logarytmiczna pokazuje wzrost wykładniczy.

## Slajd 16: Wykres 2

Czas łamania przykładowych haseł przy wybranej szybkości ataku.

## Slajd 17: Wnioski z wyników

Długość hasła bardzo mocno zwiększa bezpieczeństwo. Krótkie hasła są słabe nawet wtedy, gdy zawierają proste zamiany znaków.

## Slajd 18: Dobre praktyki

Długie hasła, menedżer haseł, 2FA, unikanie powtórzeń, brak dat i imion.

## Slajd 19: Możliwości rozwoju

Sprawdzenie wycieków haseł, integracja z API, analiza słownikowa, historia wyników, eksport raportów PDF.

## Slajd 20: Podsumowanie

Aplikacja pokazuje praktyczne wykorzystanie prostych metod matematycznych i programowania w bezpieczeństwie haseł.
