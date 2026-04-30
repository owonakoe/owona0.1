import tkinter as tk
from tkinter import font
import math

BG          = "#0f0f0f"
DISPLAY_BG  = "#1a1a1a"
BTN_NUM     = "#1e1e1e"
BTN_OP      = "#2a2a2a"
BTN_ACCENT  = "#f97316"
BTN_CLEAR   = "#ef4444"
BTN_EQUAL   = "#f97316"
TEXT_MAIN   = "#ffffff"
TEXT_SUB    = "#888888"
TEXT_BTN    = "#ffffff"
BORDER      = "#2e2e2e"

class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculatrice")
        self.resizable(False, False)
        self.configure(bg=BG)

        self.expression   = ""
        self.result_shown = False

        self.font_display   = font.Font(family="Courier New", size=36, weight="bold")
        self.font_sub       = font.Font(family="Courier New", size=13)
        self.font_btn       = font.Font(family="Courier New", size=16, weight="bold")
        self.font_btn_small = font.Font(family="Courier New", size=13)

        self._build_ui()
        self.bind("<Key>", self._on_key)

    def _build_ui(self):
        header = tk.Frame(self, bg=BG, pady=10)
        header.pack(fill="x", padx=20)
        tk.Label(header, text="CALC", bg=BG,
                 fg=BTN_ACCENT,
                 font=font.Font(family="Courier New", size=11, weight="bold"),
                 anchor="w").pack(side="left")

        disp_frame = tk.Frame(self, bg=DISPLAY_BG,
                              highlightbackground=BORDER,
                              highlightthickness=1)
        disp_frame.pack(fill="x", padx=16, pady=(0, 12))

        self.lbl_history = tk.Label(disp_frame, text="",
                                    bg=DISPLAY_BG, fg=TEXT_SUB,
                                    font=self.font_sub,
                                    anchor="e", padx=16, pady=(10, 0))
        self.lbl_history.pack(fill="x")

        self.lbl_main = tk.Label(disp_frame, text="0",
                                 bg=DISPLAY_BG, fg=TEXT_MAIN,
                                 font=self.font_display,
                                 anchor="e", padx=16, pady=(4, 14))
        self.lbl_main.pack(fill="x")

        grid = tk.Frame(self, bg=BG)
        grid.pack(padx=16, pady=(0, 16))

        buttons = [
            ("C",   0, 0, 1, BTN_CLEAR,  TEXT_BTN),
            ("+/-", 0, 1, 1, BTN_OP,     TEXT_BTN),
            ("%",   0, 2, 1, BTN_OP,     TEXT_BTN),
            ("÷",   0, 3, 1, BTN_ACCENT, TEXT_BTN),

            ("7",   1, 0, 1, BTN_NUM, TEXT_BTN),
            ("8",   1, 1, 1, BTN_NUM, TEXT_BTN),
            ("9",   1, 2, 1, BTN_NUM, TEXT_BTN),
            ("×",   1, 3, 1, BTN_ACCENT, TEXT_BTN),

            ("4",   2, 0, 1, BTN_NUM, TEXT_BTN),
            ("5",   2, 1, 1, BTN_NUM, TEXT_BTN),
            ("6",   2, 2, 1, BTN_NUM, TEXT_BTN),
            ("−",   2, 3, 1, BTN_ACCENT, TEXT_BTN),

            ("1",   3, 0, 1, BTN_NUM, TEXT_BTN),
            ("2",   3, 1, 1, BTN_NUM, TEXT_BTN),
            ("3",   3, 2, 1, BTN_NUM, TEXT_BTN),
            ("+",   3, 3, 1, BTN_ACCENT, TEXT_BTN),

            ("0",   4, 0, 2, BTN_NUM, TEXT_BTN),
            (".",   4, 2, 1, BTN_NUM, TEXT_BTN),
            ("=",   4, 3, 1, BTN_EQUAL, TEXT_BTN),
        ]

        for (txt, row, col, span, bg, fg) in buttons:
            w = 70 * span + (span - 1) * 8
            btn = tk.Button(grid,
                            text=txt,
                            width=0, height=0,
                            bg=bg, fg=fg,
                            activebackground=self._lighten(bg),
                            activeforeground=fg,
                            relief="flat",
                            bd=0,
                            cursor="hand2",
                            font=self.font_btn,
                            command=lambda t=txt: self._press(t))
            btn.grid(row=row, column=col, columnspan=span,
                     padx=4, pady=4,
                     ipadx=0, ipady=0)
            btn.config(width=w // 10)
            btn.grid_configure()
            self._style_btn(btn, w, 60)

    def _style_btn(self, btn, w, h):
        btn.config(width=1, height=1)
        frame = btn.master
        btn.config(font=self.font_btn)

    def _lighten(self, color):
        r = int(color[1:3], 16)
        g = int(color[3:5], 16)
        b = int(color[5:7], 16)
        factor = 1.25
        r = min(255, int(r * factor))
        g = min(255, int(g * factor))
        b = min(255, int(b * factor))
        return f"#{r:02x}{g:02x}{b:02x}"

    def _press(self, key):
        if key == "C":
            self.expression   = ""
            self.result_shown = False
            self._update_display("0", "")

        elif key == "=":
            if self.expression:
                try:
                    expr = (self.expression
                            .replace("×", "*")
                            .replace("÷", "/")
                            .replace("−", "-"))
                    result = eval(expr)
                    if isinstance(result, float) and result.is_integer():
                        result_str = str(int(result))
                    else:
                        result_str = f"{result:.10g}"
                    self._update_display(result_str, self.expression + " =")
                    self.expression   = result_str
                    self.result_shown = True
                except Exception:
                    self._update_display("Erreur", "")
                    self.expression   = ""
                    self.result_shown = False

        elif key == "+/-":
            if self.expression:
                try:
                    val = float(self.expression)
                    val = -val
                    self.expression = str(int(val)) if val == int(val) else str(val)
                    self._update_display(self.expression, "")
                except Exception:
                    pass

        elif key == "%":
            if self.expression:
                try:
                    val = float(self.expression) / 100
                    self.expression = str(int(val)) if val == int(val) else str(val)
                    self._update_display(self.expression, "")
                except Exception:
                    pass

        else:
            ops = {"+", "−", "×", "÷"}
            is_op = key in ops

            if self.result_shown and not is_op:
                self.expression   = ""
                self.result_shown = False

            if is_op and self.expression and self.expression[-1] in ops:
                self.expression = self.expression[:-1]

            if key == "." and "." in self.expression.split("−")[-1].split("+")[-1].split("×")[-1].split("÷")[-1]:
                return

            self.expression += key
            self._update_display(self.expression, "")

    def _update_display(self, main_text, history_text):
        if len(main_text) > 12:
            try:
                val = float(main_text)
                main_text = f"{val:.6g}"
            except Exception:
                main_text = main_text[-12:]
        self.lbl_main.config(text=main_text)
        self.lbl_history.config(text=history_text)

    def _on_key(self, event):
        mapping = {
            "0":"0","1":"1","2":"2","3":"3","4":"4",
            "5":"5","6":"6","7":"7","8":"8","9":"9",
            "+":"+", "-":"−", "*":"×", "/":"÷",
            ".":".", "Return":"=", "Escape":"C",
            "BackSpace": "⌫"
        }
        k = mapping.get(event.keysym, None)
        if k == "⌫":
            if self.expression:
                self.expression = self.expression[:-1]
                self._update_display(self.expression or "0", "")
        elif k:
            self._press(k)


if __name__ == "__main__":
    app = Calculator()
    app.update_idletasks()
    w = app.winfo_width()
    h = app.winfo_height()
    x = (app.winfo_screenwidth()  - w) // 2
    y = (app.winfo_screenheight() - h) // 2
    app.geometry(f"+{x}+{y}")
    app.mainloop()
