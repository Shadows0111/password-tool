"""
Password Toolkit - windowed (GUI) version

Uses the functions in parola_araci.py, so both files must be in the same
folder. Uses only tkinter, which comes with Python.

Run it with:  python parola_araci_gui.py
"""

import tkinter as tk
from tkinter import ttk

from parola_araci import analyze, generate_password

# Progress bar color for each strength level
COLORS = {
    "Very weak": "#d9534f",
    "Weak": "#e67e22",
    "Medium": "#f0ad4e",
    "Strong": "#5cb85c",
    "Very strong": "#2e8b57",
}


class PasswordApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Password Toolkit")
        self.geometry("480x470")
        self.minsize(440, 440)

        # The 'clam' theme lets us change the progress bar color
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("Bar.Horizontal.TProgressbar", thickness=18)

        tabs = ttk.Notebook(self)
        tabs.pack(fill="both", expand=True, padx=10, pady=10)

        self.check_tab = ttk.Frame(tabs, padding=15)
        self.generate_tab = ttk.Frame(tabs, padding=15)
        tabs.add(self.check_tab, text="Check Password")
        tabs.add(self.generate_tab, text="Generate Password")

        self._build_check_tab()
        self._build_generate_tab()

    # ---------------- Check tab ----------------
    def _build_check_tab(self):
        frame = self.check_tab

        ttk.Label(frame, text="Type your password:").pack(anchor="w")

        self.password_var = tk.StringVar()
        self.password_var.trace_add("write", lambda *_: self._update())

        self.entry = ttk.Entry(frame, textvariable=self.password_var,
                               show="•", font=("Segoe UI", 12))
        self.entry.pack(fill="x", pady=(4, 6))

        self.show_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(frame, text="Show password", variable=self.show_var,
                        command=self._toggle_show).pack(anchor="w")

        self.bar = ttk.Progressbar(frame, maximum=100,
                                   style="Bar.Horizontal.TProgressbar")
        self.bar.pack(fill="x", pady=(15, 5))

        self.level_label = ttk.Label(frame, text="Level: -",
                                     font=("Segoe UI", 12, "bold"))
        self.level_label.pack(anchor="w")

        self.entropy_label = ttk.Label(frame, text="Score: -    Entropy: -")
        self.entropy_label.pack(anchor="w", pady=(0, 10))

        ttk.Label(frame, text="Suggestions:").pack(anchor="w")
        self.suggestion_box = tk.Text(frame, height=8, wrap="word",
                                      state="disabled",
                                      font=("Segoe UI", 10), relief="flat",
                                      background="#f4f4f4")
        self.suggestion_box.pack(fill="both", expand=True, pady=(4, 0))

    def _toggle_show(self):
        self.entry.config(show="" if self.show_var.get() else "•")

    def _write_suggestions(self, text):
        self.suggestion_box.config(state="normal")
        self.suggestion_box.delete("1.0", "end")
        self.suggestion_box.insert("1.0", text)
        self.suggestion_box.config(state="disabled")

    def _update(self):
        password = self.password_var.get()
        if not password:
            self.bar["value"] = 0
            self.level_label.config(text="Level: -")
            self.entropy_label.config(text="Score: -    Entropy: -")
            self._write_suggestions("")
            return

        result = analyze(password)
        color = COLORS[result["level"]]
        ttk.Style(self).configure("Bar.Horizontal.TProgressbar",
                                  background=color)
        self.bar["value"] = result["score"]
        self.level_label.config(text=f"Level: {result['level']}")
        self.entropy_label.config(
            text=f"Score: {result['score']}/100    "
                 f"Entropy: {result['entropy']} bits")

        if result["suggestions"]:
            self._write_suggestions(
                "\n".join("• " + s for s in result["suggestions"]))
        else:
            self._write_suggestions("Great, nothing to suggest!")

    # ---------------- Generate tab ----------------
    def _build_generate_tab(self):
        frame = self.generate_tab

        ttk.Label(frame, text="Password length:").pack(anchor="w")

        row = ttk.Frame(frame)
        row.pack(fill="x", pady=(4, 10))

        self.length_var = tk.IntVar(value=16)
        self.length_label = ttk.Label(row, text="16", width=3)
        ttk.Scale(row, from_=6, to=40, orient="horizontal",
                  variable=self.length_var,
                  command=self._length_changed).pack(side="left", fill="x",
                                                     expand=True)
        self.length_label.pack(side="left", padx=(8, 0))

        self.upper_var = tk.BooleanVar(value=True)
        self.digits_var = tk.BooleanVar(value=True)
        self.symbols_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(frame, text="Uppercase letters (A-Z)",
                        variable=self.upper_var).pack(anchor="w")
        ttk.Checkbutton(frame, text="Digits (0-9)",
                        variable=self.digits_var).pack(anchor="w")
        ttk.Checkbutton(frame, text="Symbols (!@#$...)",
                        variable=self.symbols_var).pack(anchor="w")

        ttk.Button(frame, text="Generate Password",
                   command=self._generate).pack(fill="x", pady=(15, 10))

        self.result_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.result_var, state="readonly",
                  font=("Consolas", 13), justify="center").pack(fill="x")

        ttk.Button(frame, text="Copy",
                   command=self._copy).pack(fill="x", pady=(8, 0))

        self.status_label = ttk.Label(frame, text="", foreground="#2e8b57")
        self.status_label.pack(pady=(8, 0))

        self.strength_label = ttk.Label(frame, text="")
        self.strength_label.pack()

    def _length_changed(self, value):
        length = int(float(value))
        self.length_var.set(length)
        self.length_label.config(text=str(length))

    def _generate(self):
        password = generate_password(self.length_var.get(),
                                     self.upper_var.get(),
                                     self.digits_var.get(),
                                     self.symbols_var.get())
        self.result_var.set(password)
        self.status_label.config(text="")
        result = analyze(password)
        self.strength_label.config(
            text=f"Strength: {result['level']} ({result['entropy']} bits)")

    def _copy(self):
        password = self.result_var.get()
        if not password:
            self.status_label.config(text="Generate a password first.",
                                     foreground="#d9534f")
            return
        self.clipboard_clear()
        self.clipboard_append(password)
        self.status_label.config(text="Copied to clipboard!",
                                 foreground="#2e8b57")


if __name__ == "__main__":
    PasswordApp().mainloop()
