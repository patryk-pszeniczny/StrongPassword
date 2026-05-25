from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk
from tkinter.scrolledtext import ScrolledText

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from matplotlib.ticker import FuncFormatter
import pandas as pd

from src.crack_time_estimator import (
    estimate_average_crack_time_seconds,
    estimate_crack_time_seconds,
    format_duration,
)
from src.charts import (
    crack_time_comparison_data,
    entropy_data,
    length_security_data,
    password_length_combinations_data,
)
from src.formatting import format_large_int, get_strength_color
from src.password_analyzer import analyze_password
from src.password_generator import generate_passwords
from src.sample_data import build_sample_results, public_results_table


COLORS = {
    "bg": "#f8fafc",
    "sidebar": "#ffffff",
    "panel": "#ffffff",
    "panel_alt": "#f1f5f9",
    "border": "#e2e8f0",
    "text": "#0f172a",
    "muted": "#64748b",
    "primary": "#2563eb",
    "secondary": "#7c3aed",
    "success": "#16a34a",
    "warning": "#d97706",
    "danger": "#dc2626",
}

CHART_COLORS = ["#2563eb", "#16a34a", "#d97706", "#7c3aed", "#dc2626"]

ATTACK_SPEEDS = {
    "1 000 000 prób/s": 1_000_000,
    "1 000 000 000 prób/s": 1_000_000_000,
    "100 000 000 000 prób/s": 100_000_000_000,
    "Własna wartość": 10_000_000,
}

TIME_UNITS = ["automatycznie", "sekundy", "minuty", "godziny", "dni", "lata"]
MODES = ["Panel główny", "Analiza hasła", "Generator hasła", "Porównanie haseł", "Wykresy", "O projekcie"]
ABOUT_TEXT = """Cel
Program pokazuje, jak długość, alfabet znaków i przewidywalne wzorce wpływają na siłę hasła. To symulacja edukacyjna, nie narzędzie do łamania haseł.

Silne hasło
- jest długie, najlepiej 16+ znaków,
- nie zawiera imion, dat ani popularnych słów,
- nie opiera się na wzorcach typu 123456, qwerty, password,
- najlepiej jest generowane losowo i przechowywane w menedżerze haseł.

Brute force
Metoda sprawdzania kolejnych kombinacji. Koszt rośnie wykładniczo: każdy dodatkowy znak mnoży liczbę prób przez rozmiar alfabetu.

Atak słownikowy
Najpierw sprawdza popularne hasła, słowa, imiona, daty i proste zamiany znaków. Dlatego P@ssw0rd! nadal jest słabym przykładem.

Wzory
entropy = length * log2(charset_size)
combinations = charset_size ^ password_length
time = combinations / guesses_per_second

Wnioski
- długość hasła zwykle daje największy wzrost bezpieczeństwa,
- losowość jest ważniejsza niż łatwe do przewidzenia zamiany znaków,
- 2FA i menedżer haseł realnie zmniejszają ryzyko przejęcia konta.

Ograniczenia
Model nie uwzględnia wycieków danych, limitów logowania, jakości hashów ani phishingu. Wynik służy do porównania haseł na potrzeby prezentacji.
"""


class PasswordSecurityLabGUI:
    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("Password Security Lab")
        self.root.geometry("1220x780")
        self.root.minsize(1040, 680)
        self.root.configure(bg=COLORS["bg"])

        self.mode = tk.StringVar(value="Panel główny")
        self.attack_speed_label = tk.StringVar(value="1 000 000 prób/s")
        self.custom_speed = tk.StringVar(value="10000000")
        self.time_unit = tk.StringVar(value="automatycznie")
        self.analysis_password = tk.StringVar(value="Kasia2024")
        self.chart_type = tk.StringVar(value="Długość vs kombinacje")

        self._setup_styles()
        self._build_shell()
        self.show_mode("Panel główny")

    def run(self) -> None:
        self.root.mainloop()

    def _setup_styles(self) -> None:
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background=COLORS["bg"])
        style.configure("Panel.TFrame", background=COLORS["panel"])
        style.configure("Sidebar.TFrame", background=COLORS["sidebar"])
        style.configure("TLabel", background=COLORS["bg"], foreground=COLORS["text"], font=("Segoe UI", 10))
        style.configure("Muted.TLabel", background=COLORS["bg"], foreground=COLORS["muted"], font=("Segoe UI", 9))
        style.configure("Panel.TLabel", background=COLORS["panel"], foreground=COLORS["text"], font=("Segoe UI", 10))
        style.configure("Title.TLabel", background=COLORS["bg"], foreground=COLORS["text"], font=("Segoe UI", 22, "bold"))
        style.configure("Header.TLabel", background=COLORS["bg"], foreground=COLORS["text"], font=("Segoe UI", 15, "bold"))
        style.configure("CardTitle.TLabel", background=COLORS["panel"], foreground=COLORS["muted"], font=("Segoe UI", 9, "bold"))
        style.configure("CardValue.TLabel", background=COLORS["panel"], foreground=COLORS["text"], font=("Segoe UI", 16, "bold"))
        style.configure("TButton", font=("Segoe UI", 10), padding=(12, 8), background=COLORS["panel"], foreground=COLORS["text"])
        style.map("TButton", background=[("active", COLORS["panel_alt"])], foreground=[("active", COLORS["text"])])
        style.configure("Sidebar.TButton", background=COLORS["sidebar"], foreground=COLORS["text"], borderwidth=0, anchor="w")
        style.map("Sidebar.TButton", background=[("active", COLORS["panel_alt"])], foreground=[("active", COLORS["text"])])
        style.configure("Accent.TButton", background=COLORS["primary"], foreground="#ffffff", borderwidth=0)
        style.map("Accent.TButton", background=[("active", "#1d4ed8")], foreground=[("active", "#ffffff")])
        style.configure("TCheckbutton", background=COLORS["bg"], foreground=COLORS["text"], font=("Segoe UI", 10))
        style.map("TCheckbutton", background=[("active", COLORS["bg"])], foreground=[("active", COLORS["text"])])
        style.configure("TCombobox", fieldbackground=COLORS["panel"], background=COLORS["panel"], foreground=COLORS["text"])
        style.configure("Horizontal.TProgressbar", background=COLORS["primary"], troughcolor=COLORS["panel_alt"])
        style.configure(
            "Treeview",
            background=COLORS["panel"],
            fieldbackground=COLORS["panel"],
            foreground=COLORS["text"],
            rowheight=28,
            bordercolor=COLORS["border"],
        )
        style.configure("Treeview.Heading", background=COLORS["panel_alt"], foreground=COLORS["text"], font=("Segoe UI", 9, "bold"))

    def _build_shell(self) -> None:
        self.sidebar = ttk.Frame(self.root, width=260, style="Sidebar.TFrame")
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        self.main = ttk.Frame(self.root, style="TFrame")
        self.main.pack(side="left", fill="both", expand=True)

        self.content = ttk.Frame(self.main, style="TFrame")
        self.content.pack(fill="both", expand=True, padx=24, pady=20)

        self._build_sidebar()

    def _build_sidebar(self) -> None:
        tk.Frame(self.sidebar, bg=COLORS["sidebar"], height=18).pack(fill="x")

        for mode in MODES:
            ttk.Button(
                self.sidebar,
                text=mode,
                style="Sidebar.TButton",
                command=lambda selected=mode: self.show_mode(selected),
            ).pack(fill="x", padx=12, pady=3)

        self._sidebar_separator()
        self._sidebar_label("Szybkość ataku")
        speed_box = ttk.Combobox(
            self.sidebar,
            textvariable=self.attack_speed_label,
            values=list(ATTACK_SPEEDS.keys()),
            state="readonly",
        )
        speed_box.pack(fill="x", padx=18, pady=(0, 8))
        speed_box.bind("<<ComboboxSelected>>", lambda _event: self.refresh())

        self._sidebar_label("Własna wartość")
        tk.Entry(
            self.sidebar,
            textvariable=self.custom_speed,
            bg=COLORS["panel"],
            fg=COLORS["text"],
            insertbackground=COLORS["text"],
            relief="solid",
            highlightthickness=1,
            highlightbackground=COLORS["border"],
            font=("Segoe UI", 10),
        ).pack(fill="x", padx=18, ipady=6, pady=(0, 8))

        self._sidebar_label("Format czasu")
        unit_box = ttk.Combobox(self.sidebar, textvariable=self.time_unit, values=TIME_UNITS, state="readonly")
        unit_box.pack(fill="x", padx=18, pady=(0, 8))
        unit_box.bind("<<ComboboxSelected>>", lambda _event: self.refresh())

        ttk.Button(self.sidebar, text="Odśwież widok", style="Accent.TButton", command=self.refresh).pack(
            fill="x", padx=18, pady=(14, 0)
        )

        tk.Label(
            self.sidebar,
            text="Aplikacja niczego nie łamie, nie pobiera hashy i nie zapisuje wpisanych haseł.",
            bg=COLORS["sidebar"],
            fg=COLORS["muted"],
            font=("Segoe UI", 8),
            justify="left",
            wraplength=218,
        ).pack(side="bottom", anchor="w", padx=18, pady=18)

    def _sidebar_label(self, text: str) -> None:
        tk.Label(
            self.sidebar,
            text=text,
            bg=COLORS["sidebar"],
            fg=COLORS["muted"],
            font=("Segoe UI", 9, "bold"),
        ).pack(anchor="w", padx=18, pady=(10, 4))

    def _sidebar_separator(self) -> None:
        tk.Frame(self.sidebar, bg=COLORS["border"], height=1).pack(fill="x", padx=18, pady=16)

    def show_mode(self, mode: str) -> None:
        self.mode.set(mode)
        self._clear_content()
        self._render_header()

        renderers = {
            "Panel główny": self.render_dashboard,
            "Analiza hasła": self.render_analyzer,
            "Generator hasła": self.render_generator,
            "Porównanie haseł": self.render_comparison,
            "Wykresy": self.render_charts,
            "O projekcie": self.render_about,
        }
        renderers[mode]()

    def refresh(self) -> None:
        self.show_mode(self.mode.get())

    def _clear_content(self) -> None:
        for widget in self.content.winfo_children():
            widget.destroy()

    def _render_header(self) -> None:
        ttk.Label(self.content, text="Password Security Lab", style="Title.TLabel").pack(anchor="w")
        ttk.Label(
            self.content,
            text="Desktopowe Laboratorium Bezpieczeństwa Haseł: generator, analiza, porównania i wykresy do prezentacji.",
            style="Muted.TLabel",
        ).pack(anchor="w", pady=(2, 16))

    def render_dashboard(self) -> None:
        results = self.sample_results()
        fastest = results["selected_attack_seconds"].min()
        slowest = results["selected_attack_seconds"].max()
        generated = generate_passwords(1, length=16)[0]

        card_grid = ttk.Frame(self.content, style="TFrame")
        card_grid.pack(fill="x")
        cards = [
            ("Przykładowe hasła", str(len(results)), "Dane demonstracyjne"),
            ("Najkrótszy czas", format_duration(fastest, self.time_unit.get()), "W bieżącej symulacji"),
            ("Najdłuższy czas", format_duration(slowest, self.time_unit.get()), "W bieżącej symulacji"),
            ("Minimum", "16+ znaków", "Rekomendowana długość"),
        ]
        for index, (title, value, caption) in enumerate(cards):
            card_grid.columnconfigure(index, weight=1)
            self._card(card_grid, title, value, caption).grid(row=0, column=index, sticky="nsew", padx=6)

        self._section("Przykładowe silne hasło")
        self._card(self.content, "Wygenerowane lokalnie", generated, "Moduł secrets, bez random.").pack(fill="x")

        charts = ttk.Frame(self.content, style="TFrame")
        charts.pack(fill="both", expand=True, pady=(16, 0))
        charts.columnconfigure(0, weight=1)
        charts.columnconfigure(1, weight=1)
        left = self._panel(charts)
        right = self._panel(charts)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
        right.grid(row=0, column=1, sticky="nsew", padx=(8, 0))
        self._draw_entropy_chart(left, results, width=430, height=280, horizontal=True)
        self._draw_length_security_chart(right, width=430, height=280, compact=True)

    def render_analyzer(self) -> None:
        self._section("Analizator hasła")
        demo_bar = ttk.Frame(self.content, style="TFrame")
        demo_bar.pack(fill="x", pady=(0, 10))
        for sample in ["123456", "Kasia2024", "xQ9!vP2#Lm8@"]:
            ttk.Button(
                demo_bar,
                text=sample,
                command=lambda value=sample: self._set_analysis_password(value),
            ).pack(side="left", padx=(0, 8))

        entry = tk.Entry(
            self.content,
            textvariable=self.analysis_password,
            bg=COLORS["panel"],
            fg=COLORS["text"],
            insertbackground=COLORS["text"],
            relief="solid",
            highlightthickness=1,
            highlightbackground=COLORS["border"],
            font=("Segoe UI", 13),
        )
        entry.pack(fill="x", ipady=9, pady=(0, 12))
        entry.bind("<KeyRelease>", lambda _event: self._render_analysis_result())

        self.analysis_result_frame = ttk.Frame(self.content, style="TFrame")
        self.analysis_result_frame.pack(fill="both", expand=True)
        self._render_analysis_result()

    def _set_analysis_password(self, password: str) -> None:
        self.analysis_password.set(password)
        self._render_analysis_result()

    def _render_analysis_result(self) -> None:
        for widget in self.analysis_result_frame.winfo_children():
            widget.destroy()

        password = self.analysis_password.get()
        result = analyze_password(password)
        average = estimate_average_crack_time_seconds(result.combinations, self.guesses_per_second())
        maximum = estimate_crack_time_seconds(result.combinations, self.guesses_per_second())

        top = ttk.Frame(self.analysis_result_frame, style="TFrame")
        top.pack(fill="x", pady=(0, 12))
        badge_color = get_strength_color(result.strength_label)
        tk.Label(
            top,
            text=result.strength_label,
            bg=badge_color,
            fg="#ffffff",
            font=("Segoe UI", 12, "bold"),
            padx=18,
            pady=8,
        ).pack(side="left")
        ttk.Progressbar(top, value=result.score, maximum=100, length=260).pack(side="left", padx=14)
        ttk.Label(top, text=f"Ocena: {result.score}/100", style="Muted.TLabel").pack(side="left")

        metrics = ttk.Frame(self.analysis_result_frame, style="TFrame")
        metrics.pack(fill="x")
        data = [
            ("Długość", str(result.length), "Liczba znaków"),
            ("Alfabet", str(result.charset_size), "Szacowany rozmiar"),
            ("Entropia", f"{result.entropy_bits:.1f} bitów", "Nieprzewidywalność"),
            ("Kombinacje", format_large_int(result.combinations), "Przestrzeń brute force"),
        ]
        for index, item in enumerate(data):
            metrics.columnconfigure(index, weight=1)
            self._card(metrics, *item).grid(row=0, column=index, sticky="nsew", padx=6)

        time_row = ttk.Frame(self.analysis_result_frame, style="TFrame")
        time_row.pack(fill="x", pady=(12, 0))
        time_row.columnconfigure(0, weight=1)
        time_row.columnconfigure(1, weight=1)
        self._card(time_row, "Średni czas", format_duration(average, self.time_unit.get()), "Połowa kombinacji").grid(
            row=0, column=0, sticky="nsew", padx=(0, 6)
        )
        self._card(time_row, "Maksymalny czas", format_duration(maximum, self.time_unit.get()), "Najgorszy przypadek").grid(
            row=0, column=1, sticky="nsew", padx=(6, 0)
        )

        tk.Label(
            self.analysis_result_frame,
            text=self._analysis_interpretation(result.score, result.entropy_bits, result.length),
            bg=COLORS["panel_alt"],
            fg=COLORS["text"],
            justify="left",
            wraplength=920,
            padx=14,
            pady=10,
            font=("Segoe UI", 10),
        ).pack(fill="x", pady=(12, 0))

        lists = ttk.Frame(self.analysis_result_frame, style="TFrame")
        lists.pack(fill="both", expand=True, pady=(14, 0))
        lists.columnconfigure(0, weight=1)
        lists.columnconfigure(1, weight=1)
        self._message_list(lists, "Ostrzeżenia", result.warnings or ["Brak krytycznych ostrzeżeń."], 0)
        self._message_list(lists, "Sugestie", result.suggestions or ["Hasło spełnia podstawowe wymagania."], 1)

    def render_generator(self) -> None:
        self._section("Generator silnych haseł")
        controls = ttk.Frame(self.content, style="TFrame")
        controls.pack(fill="x", pady=(0, 12))

        length_var = tk.IntVar(value=16)
        count_var = tk.IntVar(value=5)
        lower_var = tk.BooleanVar(value=True)
        upper_var = tk.BooleanVar(value=True)
        digits_var = tk.BooleanVar(value=True)
        symbols_var = tk.BooleanVar(value=True)
        similar_var = tk.BooleanVar(value=True)

        left = self._panel(controls)
        right = self._panel(controls)
        left.pack(side="left", fill="both", expand=True, padx=(0, 8))
        right.pack(side="left", fill="both", expand=True, padx=(8, 0))

        self._field_spinbox(left, "Długość hasła", length_var, 4, 64)
        self._field_spinbox(left, "Liczba haseł", count_var, 1, 20)
        ttk.Checkbutton(left, text="Wyklucz podobne znaki: O, 0, l, 1, I", variable=similar_var).pack(anchor="w", padx=14, pady=8)

        for text, variable in [
            ("Małe litery", lower_var),
            ("Duże litery", upper_var),
            ("Cyfry", digits_var),
            ("Znaki specjalne", symbols_var),
        ]:
            ttk.Checkbutton(right, text=text, variable=variable).pack(anchor="w", padx=14, pady=8)

        output = ScrolledText(
            self.content,
            height=10,
            bg=COLORS["panel"],
            fg=COLORS["text"],
            insertbackground=COLORS["text"],
            relief="solid",
            highlightthickness=1,
            highlightbackground=COLORS["border"],
            font=("Consolas", 11),
        )
        output.pack(fill="both", expand=True, pady=(4, 10))

        table_frame = ttk.Frame(self.content, style="TFrame")
        table_frame.pack(fill="both", expand=True)

        def generate() -> None:
            try:
                passwords = generate_passwords(
                    count=count_var.get(),
                    length=length_var.get(),
                    use_lowercase=lower_var.get(),
                    use_uppercase=upper_var.get(),
                    use_digits=digits_var.get(),
                    use_symbols=symbols_var.get(),
                    exclude_similar=similar_var.get(),
                )
            except ValueError as error:
                messagebox.showerror("Błąd generatora", str(error))
                return

            output.delete("1.0", tk.END)
            output.insert(tk.END, "\n".join(passwords))
            table = self._generated_password_table(passwords)
            self._replace_tree(table_frame, table)

        ttk.Button(self.content, text="Generuj hasła", style="Accent.TButton", command=generate).pack(anchor="w", pady=(0, 10))

    def render_comparison(self) -> None:
        self._section("Tabela porównawcza haseł")
        table = public_results_table(self.sample_results())
        self._replace_tree(self.content, table)

    def render_charts(self) -> None:
        self._section("Wykresy")
        toolbar = ttk.Frame(self.content, style="TFrame")
        toolbar.pack(fill="x", pady=(0, 10))
        chart_box = ttk.Combobox(
            toolbar,
            textvariable=self.chart_type,
            values=[
                "Długość vs kombinacje",
                "Czas łamania haseł",
                "Entropia haseł",
                "Długość vs czas",
            ],
            state="readonly",
        )
        chart_box.pack(side="left", padx=(0, 8))
        ttk.Button(toolbar, text="Pokaż", style="Accent.TButton", command=self._render_selected_chart).pack(side="left")

        self.chart_frame = self._panel(self.content)
        self.chart_frame.pack(fill="both", expand=True)
        self._render_selected_chart()

    def _render_selected_chart(self) -> None:
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        selected = self.chart_type.get()
        if selected == "Długość vs kombinacje":
            self._draw_combinations_chart(self.chart_frame, width=880, height=440)
        elif selected == "Czas łamania haseł":
            self._draw_crack_time_chart(self.chart_frame, self.sample_results(), width=880, height=440)
        elif selected == "Entropia haseł":
            self._draw_entropy_chart(self.chart_frame, self.sample_results(), width=880, height=440)
        else:
            self._draw_length_security_chart(self.chart_frame, width=880, height=440)

    def render_about(self) -> None:
        self._section("O projekcie")
        text = ScrolledText(
            self.content,
            bg=COLORS["panel"],
            fg=COLORS["text"],
            relief="solid",
            highlightthickness=1,
            highlightbackground=COLORS["border"],
            font=("Segoe UI", 11),
            wrap="word",
            height=22,
        )
        text.pack(fill="both", expand=True)
        text.insert(tk.END, ABOUT_TEXT)
        text.configure(state="disabled")

    def _analysis_interpretation(self, score: int, entropy_bits: float, length: int) -> str:
        if score < 30:
            return (
                "Interpretacja: słabe hasło. Krótka długość, popularny wzorzec lub same cyfry mocno ograniczają liczbę kombinacji."
            )
        if score < 60:
            return (
                "Interpretacja: średnie hasło. Zwiększ długość i usuń przewidywalne fragmenty, szczególnie rok, imię lub słowo."
            )
        if score < 80:
            return (
                "Interpretacja: silne hasło. Do ważnych kont warto celować w 16+ znaków i brak rozpoznawalnych wzorców."
            )
        return (
            f"Interpretacja: bardzo silne hasło. Ma {length} znaków i około {entropy_bits:.1f} bitów entropii."
        )

    def _card(self, parent: tk.Widget, title: str, value: str, caption: str) -> tk.Frame:
        frame = tk.Frame(parent, bg=COLORS["panel"], highlightbackground=COLORS["border"], highlightthickness=1, padx=14, pady=12)
        tk.Label(frame, text=title.upper(), bg=COLORS["panel"], fg=COLORS["muted"], font=("Segoe UI", 8, "bold")).pack(anchor="w")
        tk.Label(frame, text=value, bg=COLORS["panel"], fg=COLORS["text"], font=("Segoe UI", 15, "bold"), wraplength=260).pack(
            anchor="w", pady=(7, 2)
        )
        tk.Label(frame, text=caption, bg=COLORS["panel"], fg=COLORS["muted"], font=("Segoe UI", 9), wraplength=260).pack(anchor="w")
        return frame

    def _panel(self, parent: tk.Widget) -> tk.Frame:
        return tk.Frame(parent, bg=COLORS["panel"], highlightbackground=COLORS["border"], highlightthickness=1, padx=10, pady=10)

    def _section(self, title: str) -> None:
        ttk.Label(self.content, text=title, style="Header.TLabel").pack(anchor="w", pady=(2, 10))

    def _message_list(self, parent: tk.Widget, title: str, items: list[str], column: int) -> None:
        panel = self._panel(parent)
        panel.grid(row=0, column=column, sticky="nsew", padx=6)
        tk.Label(panel, text=title, bg=COLORS["panel"], fg=COLORS["text"], font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=(0, 8))
        for item in items:
            tk.Label(panel, text="• " + item, bg=COLORS["panel"], fg=COLORS["text"], justify="left", wraplength=420).pack(
                anchor="w", pady=3
            )

    def _field_spinbox(self, parent: tk.Widget, label: str, variable: tk.IntVar, minimum: int, maximum: int) -> None:
        tk.Label(parent, text=label, bg=COLORS["panel"], fg=COLORS["muted"], font=("Segoe UI", 9, "bold")).pack(
            anchor="w", padx=14, pady=(8, 4)
        )
        tk.Spinbox(
            parent,
            from_=minimum,
            to=maximum,
            textvariable=variable,
            bg=COLORS["panel_alt"],
            fg=COLORS["text"],
            insertbackground=COLORS["text"],
            relief="solid",
            highlightthickness=1,
            highlightbackground=COLORS["border"],
            font=("Segoe UI", 10),
        ).pack(anchor="w", padx=14, ipady=5)

    def _replace_tree(self, parent: tk.Widget, data: pd.DataFrame) -> None:
        for widget in parent.winfo_children():
            widget.destroy()

        container = ttk.Frame(parent, style="TFrame")
        container.pack(fill="both", expand=True)
        tree = ttk.Treeview(container, columns=list(data.columns), show="headings")
        y_scroll = ttk.Scrollbar(container, orient="vertical", command=tree.yview)
        x_scroll = ttk.Scrollbar(container, orient="horizontal", command=tree.xview)
        tree.configure(yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set)

        for column in data.columns:
            tree.heading(column, text=column)
            width = 170 if column in {"Hasło", "Liczba kombinacji"} else 135
            tree.column(column, width=width, minwidth=90, anchor="w")

        for _, row in data.iterrows():
            tree.insert("", "end", values=[row[column] for column in data.columns])

        tree.grid(row=0, column=0, sticky="nsew")
        y_scroll.grid(row=0, column=1, sticky="ns")
        x_scroll.grid(row=1, column=0, sticky="ew")
        container.rowconfigure(0, weight=1)
        container.columnconfigure(0, weight=1)

    def _generated_password_table(self, passwords: list[str]) -> pd.DataFrame:
        rows = []
        for password in passwords:
            result = analyze_password(password)
            rows.append(
                {
                    "Hasło": password,
                    "Długość": result.length,
                    "Alfabet": result.charset_size,
                    "Entropia": f"{result.entropy_bits:.1f}",
                    "Ocena": result.score,
                    "Poziom": result.strength_label,
                }
            )
        return pd.DataFrame(rows)

    def guesses_per_second(self) -> int:
        if self.attack_speed_label.get() != "Własna wartość":
            return ATTACK_SPEEDS[self.attack_speed_label.get()]
        try:
            return max(1, int(self.custom_speed.get().strip()))
        except ValueError:
            return 10_000_000

    def sample_results(self) -> pd.DataFrame:
        return build_sample_results(self.guesses_per_second(), self.time_unit.get())

    def _create_figure(self, width: int, height: int) -> tuple[Figure, object]:
        figure = Figure(figsize=(width / 100, height / 100), dpi=100, facecolor=COLORS["panel"])
        axes = figure.add_subplot(111)
        axes.set_facecolor(COLORS["panel"])
        axes.tick_params(colors=COLORS["muted"], labelsize=8)
        axes.xaxis.label.set_color(COLORS["muted"])
        axes.yaxis.label.set_color(COLORS["muted"])
        axes.title.set_color(COLORS["text"])
        axes.grid(True, color=COLORS["border"], alpha=0.9, linewidth=0.8)
        for spine in axes.spines.values():
            spine.set_color(COLORS["border"])
        return figure, axes

    def _embed_figure(self, parent: tk.Widget, figure: Figure) -> None:
        figure.tight_layout(pad=2.0)
        canvas = FigureCanvasTkAgg(figure, master=parent)
        widget = canvas.get_tk_widget()
        widget.configure(bg=COLORS["panel"], highlightthickness=0)
        widget.pack(fill="both", expand=True)
        canvas.draw()

    def _draw_combinations_chart(self, parent: tk.Widget, width: int, height: int) -> None:
        figure, axes = self._create_figure(width, height)
        chart_data = password_length_combinations_data()

        for index, (label, group) in enumerate(chart_data.groupby("Profil")):
            axes.plot(
                group["Długość"],
                group["Liczba kombinacji"],
                marker="o",
                linewidth=2.2,
                markersize=4,
                color=CHART_COLORS[index % len(CHART_COLORS)],
                label=label,
            )

        axes.set_yscale("log")
        axes.set_title("Długość hasła a liczba kombinacji", fontsize=13, fontweight="bold", pad=12)
        axes.set_xlabel("Długość hasła")
        axes.set_ylabel("Liczba kombinacji (skala log)")
        axes.set_xticks([4, 8, 12, 16, 20])
        axes.legend(facecolor=COLORS["panel"], edgecolor=COLORS["border"], labelcolor=COLORS["text"], fontsize=8)
        self._embed_figure(parent, figure)

    def _draw_entropy_chart(
        self,
        parent: tk.Widget,
        results: pd.DataFrame,
        width: int,
        height: int,
        horizontal: bool = False,
    ) -> None:
        figure, axes = self._create_figure(width, height)
        chart_data = entropy_data(results)
        labels = chart_data["Hasło"].tolist()
        values = chart_data["entropy_bits"].tolist()
        colors = [get_strength_color(str(label)) for label in chart_data["Poziom"]]

        if horizontal:
            labels = [self._short_label(label, 14) for label in labels]
            labels.reverse()
            values.reverse()
            colors.reverse()
            axes.barh(labels, values, color=colors, edgecolor=COLORS["panel"], linewidth=0.8)
            for threshold, color, label in [
                (30, COLORS["danger"], "30"),
                (50, COLORS["warning"], "50"),
                (80, COLORS["secondary"], "80"),
            ]:
                axes.axvline(threshold, color=color, linestyle="--", linewidth=1.0, alpha=0.85)
                axes.text(threshold + 1, -0.55, label, color=color, fontsize=8, va="bottom")
            axes.set_title("Entropia haseł", fontsize=12, fontweight="bold", pad=10)
            axes.set_xlabel("Bity entropii")
            axes.set_ylabel("")
            axes.set_xlim(0, max(100, max(values) + 10))
            axes.tick_params(axis="y", labelsize=7)
        else:
            axes.bar(labels, values, color=colors, edgecolor=COLORS["panel"], linewidth=0.8)
            for threshold, color, label in [
                (30, COLORS["danger"], "30 bitów: słabe"),
                (50, COLORS["warning"], "50 bitów: średnie"),
                (80, COLORS["secondary"], "80 bitów: bardzo silne"),
            ]:
                axes.axhline(threshold, color=color, linestyle="--", linewidth=1.2, alpha=0.9)
                axes.text(len(labels) - 0.55, threshold + 1.5, label, color=color, fontsize=8, ha="right")

            axes.set_title("Entropia przykładowych haseł", fontsize=13, fontweight="bold", pad=12)
            axes.set_ylabel("Entropia (bity)")
            axes.set_xlabel("Hasło demonstracyjne")
            axes.set_ylim(0, max(100, max(values) + 10))
            axes.tick_params(axis="x", rotation=28)
        self._embed_figure(parent, figure)

    def _short_label(self, value: str, limit: int) -> str:
        if len(value) <= limit:
            return value
        return value[: limit - 1] + "…"

    def _draw_crack_time_chart(self, parent: tk.Widget, results: pd.DataFrame, width: int, height: int) -> None:
        figure, axes = self._create_figure(width, height)
        chart_data = crack_time_comparison_data(results)
        labels = chart_data["Hasło"].tolist()
        values = [max(float(value), 1e-9) for value in chart_data["Czas łamania (s)"]]
        colors = [get_strength_color(str(label)) for label in chart_data["Poziom"]]

        axes.bar(labels, values, color=colors, edgecolor=COLORS["panel"], linewidth=0.8)
        axes.set_yscale("log")
        axes.set_title("Szacowany maksymalny czas łamania haseł", fontsize=13, fontweight="bold", pad=12)
        axes.set_ylabel("Czas w sekundach (skala log)")
        axes.set_xlabel("Hasło demonstracyjne")
        axes.tick_params(axis="x", rotation=28)

        for index, row in chart_data.iterrows():
            y = max(float(row["Czas łamania (s)"]), 1e-9)
            axes.text(index, y * 1.15, str(row["selected_attack_time"]), color=COLORS["muted"], fontsize=7, ha="center")

        self._embed_figure(parent, figure)

    def _draw_length_security_chart(self, parent: tk.Widget, width: int, height: int, compact: bool = False) -> None:
        figure, axes = self._create_figure(width, height)
        chart_data = length_security_data(self.guesses_per_second())
        lengths = chart_data["Długość"].tolist()
        years = chart_data["Czas łamania (lata)"].tolist()

        axes.fill_between(lengths, years, color=COLORS["primary"], alpha=0.18)
        axes.plot(lengths, years, color=COLORS["primary"], marker="o", linewidth=2.6, markersize=4)
        axes.set_yscale("log")
        axes.set_title(
            "Długość a czas łamania" if compact else "Wpływ długości hasła na odporność brute force",
            fontsize=12 if compact else 13,
            fontweight="bold",
            pad=10 if compact else 12,
        )
        axes.set_xlabel("Długość" if compact else "Długość hasła")
        axes.set_ylabel("Lata (log)" if compact else "Czas łamania w latach (skala log)")
        axes.set_xticks([4, 8, 12, 16, 20])
        axes.yaxis.set_major_formatter(FuncFormatter(lambda value, _position: self._format_year_tick(value)))
        axes.tick_params(axis="y", labelsize=7 if compact else 8)

        if not compact:
            axes.annotate(
                "Każdy dodatkowy znak mnoży liczbę kombinacji przez 94",
                xy=(16, years[12]),
                xytext=(9, years[-1] / 1_000_000),
                color=COLORS["text"],
                fontsize=8,
                arrowprops={"arrowstyle": "->", "color": COLORS["primary"], "lw": 1.3},
            )
        self._embed_figure(parent, figure)

    def _format_year_tick(self, value: float) -> str:
        if value <= 0:
            return ""
        if value < 0.01:
            return "<0.01"
        if value < 1_000:
            return f"{value:g}"
        if value < 1_000_000:
            return f"{value / 1_000:g}k"
        if value < 1_000_000_000:
            return f"{value / 1_000_000:g}M"
        return f"{value / 1_000_000_000:g}B"


def main() -> None:
    PasswordSecurityLabGUI().run()


if __name__ == "__main__":
    main()
