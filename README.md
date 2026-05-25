# Password Security Lab

Desktopowa aplikacja GUI do analizy siły haseł, generowania silnych haseł oraz edukacyjnego szacowania czasu łamania metodą brute force.

Projekt jest przygotowany jako materiał demonstracyjny do proseminarium informatycznego: **Bezpieczeństwo haseł oraz implementacja generatora i analizatora siły haseł w Pythonie**.

## Funkcje

- okienkowa aplikacja Tkinter w jasnym, minimalistycznym motywie,
- analizator siły hasła z oceną 0-100,
- generator haseł oparty o moduł `secrets`,
- obliczanie rozmiaru alfabetu, liczby kombinacji i entropii,
- szacowanie średniego i maksymalnego czasu brute force,
- porównanie przykładowych haseł demonstracyjnych,
- wykresy Matplotlib osadzone bezpośrednio w oknie aplikacji,
- sekcja edukacyjna z definicjami, wzorami i ograniczeniami modelu.

## Wymagania

- Python 3.11+
- Pandas
- Matplotlib
- Tkinter, który jest częścią standardowej instalacji Pythona

## Instalacja

```bash
pip install -r requirements.txt
```

## Uruchomienie

```bash
python app.py
```

Jeżeli globalna komenda `python` nie działa, użyj interpretera z wirtualnego środowiska:

```powershell
.\.venv\Scripts\python.exe app.py
```

W PyCharm można uruchomić bezpośrednio plik `app.py`. Aplikacja otwiera normalne okno desktopowe, bez przeglądarki i bez serwera webowego.

## Struktura projektu

```text
.
├── app.py
├── gui_app.py
├── requirements.txt
├── README.md
├── src/
│   ├── __init__.py
│   ├── password_generator.py
│   ├── password_analyzer.py
│   ├── crack_time_estimator.py
│   ├── sample_data.py
│   ├── charts.py
│   └── formatting.py
├── assets/
│   └── .gitkeep
└── docs/
    ├── opis_aplikacji.md
    ├── presentation_notes.md
    └── screenshots_guide.md
```

## Przykładowe dane

Aplikacja używa demonstracyjnej listy haseł:

```text
123456
password
qwerty123
student123
Kasia2024
Admin2024!
Matura2026!
P@ssw0rd!
xQ9!vP2#Lm8@
vR8#kL2!zP9$qW4@
```

Te hasła są jawne, ponieważ służą wyłącznie do prezentacji i porównania wyników.

## Opis algorytmu

Analizator sprawdza długość hasła, klasy znaków, popularne słabe wzorce, rok z zakresu 1900-2099, powtarzalne znaki oraz przypadki typu imię lub słowo plus rok.

Rozmiar przestrzeni kombinacji:

```text
combinations = charset_size ^ password_length
```

Entropia:

```text
entropy = password_length * log2(charset_size)
```

Szacowany maksymalny czas brute force:

```text
time = combinations / guesses_per_second
```

Średni przypadek jest liczony jako połowa maksymalnego czasu.

## Charakter edukacyjny

Aplikacja nie łamie realnych haseł, nie pobiera hashy, nie wykonuje ataków na systemy i nie wysyła danych do internetu. Wpisane hasła są analizowane lokalnie w pamięci działania programu i nie są zapisywane do plików.
