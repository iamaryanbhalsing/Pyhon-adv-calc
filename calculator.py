import tkinter as tk
from tkinter import messagebox
import math

# Font styles
LARGE_FONT_STYLE = ("Arial", 36, "bold")
SMALL_FONT_STYLE = ("Arial", 16)
DIGITS_FONT_STYLE = ("Arial", 24, "bold")
DEFAULT_FONT_STYLE = ("Arial", 18, "bold")

# Light theme
OFF_WHITE = "#F8FAFF"
WHITE = "#FFFFFF"
LIGHT_BLUE = "#A5D6FF"
LIGHT_GRAY = "#F5F5F5"
LABEL_COLOR = "#1E1E2E"

# Dark theme
DARK_BG = "#1A1B27"
DARK_DISPLAY = "#24283B"
DARK_TEXT = "#C0CAF5"
DARK_BUTTON = "#2A2D3F"
DARK_OPERATOR = "#3D4266"
DARK_EQUAL = "#7AA2F7"
DARK_ACCENT = "#BB9AF7"

class Calculator:
    def __init__(self):
        self.window = tk.Tk()
        self.window.geometry("390x780")
        self.window.resizable(0, 0)
        self.window.title("Scientific Calculator")
        
        self.is_dark_mode = False
        self.total_expression = ""
        self.current_expression = ""
        self.memory = 0.0
        self.history = []
        self.scientific_mode = False
        
        self.display_frame = self.create_display_frame()
        self.total_label, self.label = self.create_display_labels()
        self.buttons_frame = self.create_buttons_frame()
        
        self.create_all_buttons()
        self.bind_keys()
        self.apply_theme()

    def apply_theme(self):
        bg = DARK_BG if self.is_dark_mode else LIGHT_GRAY
        display_bg = DARK_DISPLAY if self.is_dark_mode else LIGHT_GRAY
        text_color = DARK_TEXT if self.is_dark_mode else LABEL_COLOR
        
        self.window.configure(bg=bg)
        self.display_frame.configure(bg=display_bg)
        self.buttons_frame.configure(bg=bg)
        
        self.total_label.configure(bg=display_bg, fg=text_color)
        self.label.configure(bg=display_bg, fg=text_color)

    def toggle_theme(self):
        self.is_dark_mode = not self.is_dark_mode
        self.apply_theme()
        self.refresh_buttons()

    def toggle_scientific(self):
        self.scientific_mode = not self.scientific_mode
        self.refresh_buttons()

    def refresh_buttons(self):
        for widget in self.buttons_frame.winfo_children():
            widget.destroy()
        self.create_all_buttons()

    def create_display_frame(self):
        frame = tk.Frame(self.window, height=220, bg=LIGHT_GRAY)
        frame.pack(expand=True, fill="both")
        return frame

    def create_display_labels(self):
        total_label = tk.Label(self.display_frame, text=self.total_expression, anchor=tk.E, 
                               bg=LIGHT_GRAY, fg=LABEL_COLOR, padx=20, font=SMALL_FONT_STYLE)
        total_label.pack(expand=True, fill='both')
        
        label = tk.Label(self.display_frame, text=self.current_expression, anchor=tk.E, 
                         bg=LIGHT_GRAY, fg=LABEL_COLOR, padx=20, font=LARGE_FONT_STYLE)
        label.pack(expand=True, fill='both')
        return total_label, label

    def create_buttons_frame(self):
        frame = tk.Frame(self.window)
        frame.pack(expand=True, fill="both")
        return frame

    def add_to_expression(self, value):
        self.current_expression += str(value)
        self.update_label()

    def append_operator(self, operator):
        if self.current_expression == "" and self.total_expression == "":
            return
        self.total_expression += self.current_expression + operator
        self.current_expression = ""
        self.update_total_label()
        self.update_label()

    def evaluate(self):
        self.total_expression += self.current_expression
        self.update_total_label()
        try:
            result = eval(self.total_expression, {"__builtins__": {}}, {
                "sin": math.sin, "cos": math.cos, "tan": math.tan,
                "sqrt": math.sqrt, "pi": math.pi, "e": math.e
            })
            self.history.append(f"{self.total_expression} = {result:.6g}")
            if len(self.history) > 15:
                self.history.pop(0)
            self.current_expression = str(result)
            self.total_expression = ""
        except Exception:
            self.current_expression = "Error"
        finally:
            self.update_label()

    def clear(self):
        self.current_expression = ""
        self.total_expression = ""
        self.update_label()
        self.update_total_label()

    def backspace(self):
        self.current_expression = self.current_expression[:-1]
        self.update_label()

    def percentage(self):
        if self.current_expression:
            try:
                self.current_expression = str(float(self.current_expression) / 100)
                self.update_label()
            except:
                self.current_expression = "Error"

    def square(self):
        if self.current_expression:
            try:
                self.current_expression = str(float(self.current_expression) ** 2)
                self.update_label()
            except:
                pass

    def sqrt(self):
        if self.current_expression:
            try:
                self.current_expression = str(math.sqrt(float(self.current_expression)))
                self.update_label()
            except:
                pass

    def factorial(self):
        if self.current_expression:
            try:
                num = int(float(self.current_expression))
                if num < 0 or num > 20:  # Limit to avoid huge numbers
                    self.current_expression = "Error"
                else:
                    self.current_expression = str(math.factorial(num))
                self.update_label()
            except:
                self.current_expression = "Error"

    def exponent(self):
        if self.current_expression:
            self.total_expression += self.current_expression + "**"
            self.current_expression = ""
            self.update_total_label()
            self.update_label()

    def scientific_function(self, func):
        if self.current_expression:
            try:
                val = float(self.current_expression)
                if func == "sin":
                    result = math.sin(math.radians(val))
                elif func == "cos":
                    result = math.cos(math.radians(val))
                elif func == "tan":
                    result = math.tan(math.radians(val))
                elif func == "log":
                    result = math.log10(val)
                self.current_expression = str(result)
                self.update_label()
            except:
                self.current_expression = "Error"

    def memory_add(self):
        try:
            if self.current_expression:
                self.memory += float(self.current_expression)
        except:
            pass

    def memory_clear(self):
        self.memory = 0.0

    def memory_recall(self):
        self.current_expression = str(self.memory)
        self.update_label()

    def show_history(self):
        if not self.history:
            messagebox.showinfo("History", "No calculations yet.")
            return
        history_text = "\n".join(self.history[-8:])
        messagebox.showinfo("Calculation History (Recent)", history_text)

    def create_all_buttons(self):
        # Row 0: Top controls
        controls = [
            ("🌗", self.toggle_theme, 0, 0),
            ("⌫", self.backspace, 0, 1),
            ("%", self.percentage, 0, 2),
            ("C", self.clear, 0, 3),
            ("Sci", self.toggle_scientific, 0, 4)
        ]
        for text, cmd, r, c in controls:
            color = DARK_ACCENT if self.is_dark_mode else "#FF9E80"
            btn = tk.Button(self.buttons_frame, text=text, bg=color, fg="white", 
                            font=DEFAULT_FONT_STYLE, borderwidth=0, command=cmd)
            btn.grid(row=r, column=c, sticky=tk.NSEW, padx=1, pady=1)

        # Memory row
        mem_row = [("MC", self.memory_clear), ("MR", self.memory_recall), 
                   ("M+", self.memory_add), ("Hist", self.show_history)]
        for i, (text, cmd) in enumerate(mem_row):
            btn = tk.Button(self.buttons_frame, text=text, 
                            bg=DARK_OPERATOR if self.is_dark_mode else OFF_WHITE,
                            fg=DARK_TEXT if self.is_dark_mode else LABEL_COLOR, 
                            font=DEFAULT_FONT_STYLE, borderwidth=0, command=cmd)
            btn.grid(row=1, column=i, sticky=tk.NSEW, padx=1, pady=1)

        # Digits
        digits = {
            7: (2, 0), 8: (2, 1), 9: (2, 2),
            4: (3, 0), 5: (3, 1), 6: (3, 2),
            1: (4, 0), 2: (4, 1), 3: (4, 2),
            0: (5, 1), '.': (5, 0)
        }
        for digit, (r, c) in digits.items():
            bg = DARK_BUTTON if self.is_dark_mode else WHITE
            fg = DARK_TEXT if self.is_dark_mode else LABEL_COLOR
            btn = tk.Button(self.buttons_frame, text=str(digit), bg=bg, fg=fg, 
                            font=DIGITS_FONT_STYLE, borderwidth=0,
                            command=lambda x=digit: self.add_to_expression(x))
            btn.grid(row=r, column=c, sticky=tk.NSEW, padx=1, pady=1)

        # Basic operators
        operators = [
            ("÷", "/", 2, 3), ("×", "*", 3, 3),
            ("−", "-", 4, 3), ("+", "+", 5, 3)
        ]
        for text, op, r, c in operators:
            btn = tk.Button(self.buttons_frame, text=text, 
                            bg=DARK_OPERATOR if self.is_dark_mode else OFF_WHITE,
                            fg=DARK_TEXT if self.is_dark_mode else LABEL_COLOR,
                            font=DEFAULT_FONT_STYLE, borderwidth=0,
                            command=lambda x=op: self.append_operator(x))
            btn.grid(row=r, column=c, sticky=tk.NSEW, padx=1, pady=1)

        # Equals
        equals_btn = tk.Button(self.buttons_frame, text="=", 
                               bg=LIGHT_BLUE if not self.is_dark_mode else DARK_EQUAL,
                               fg="white", font=DEFAULT_FONT_STYLE, borderwidth=0,
                               command=self.evaluate)
        equals_btn.grid(row=5, column=4, rowspan=2, sticky=tk.NSEW, padx=1, pady=1)

        # Scientific functions
        if self.scientific_mode:
            sci_functions = [
                ("sin", lambda: self.scientific_function("sin"), 2, 4),
                ("cos", lambda: self.scientific_function("cos"), 3, 4),
                ("tan", lambda: self.scientific_function("tan"), 4, 4),
                ("log", lambda: self.scientific_function("log"), 1, 4),
                ("√x", self.sqrt, 6, 0),
                ("x²", self.square, 6, 1),
                ("xʸ", self.exponent, 6, 2),
                ("n!", self.factorial, 6, 3),
                ("π", lambda: self.add_to_expression(math.pi), 6, 4)
            ]
            for text, cmd, r, c in sci_functions:
                btn = tk.Button(self.buttons_frame, text=text, 
                                bg=DARK_ACCENT if self.is_dark_mode else "#B4E4FF",
                                fg="white", font=DEFAULT_FONT_STYLE, borderwidth=0, command=cmd)
                btn.grid(row=r, column=c, sticky=tk.NSEW, padx=1, pady=1)

        # Grid weights
        for i in range(7):
            self.buttons_frame.rowconfigure(i, weight=1)
        for i in range(5):
            self.buttons_frame.columnconfigure(i, weight=1)

    def bind_keys(self):
        self.window.bind("<Return>", lambda e: self.evaluate())
        self.window.bind("<BackSpace>", lambda e: self.backspace())
        for key in "0123456789.":
            self.window.bind(key, lambda e, d=key: self.add_to_expression(d))
        for key in "+-*/":
            self.window.bind(key, lambda e, op=key: self.append_operator(op))

    def update_total_label(self):
        expr = self.total_expression
        replacements = {"/": "÷", "*": "×", "-": "−", "+": "+"}
        for op, sym in replacements.items():
            expr = expr.replace(op, f' {sym} ')
        self.total_label.config(text=expr)

    def update_label(self):
        display_text = self.current_expression[:15] if len(self.current_expression) > 15 else self.current_expression
        self.label.config(text=display_text)

    def run(self):
        self.window.mainloop()


if __name__ == "__main__":
    calc = Calculator()
    calc.run()