# =====================================================
#  Scientific Calculator (Tkinter)
#  Features: Scientific functions, Themes, History, DEG/RAD
# =====================================================

# ---------- Step 1: Libraries import karna ----------
import tkinter as tk
import math

# ---------- Step 2: Themes (rang ki settings) ----------
THEMES = {
    "Dark": {
        "bg": "#1e1e2e",
        "screen": "#2b2b3d",
        "screen_fg": "#ffffff",
        "sub_fg": "#9aa0b5",
        "panel": "#2b2b3d",
        "panel_fg": "#ffffff",
        "num": ("#3d3d5c", "#ffffff"),
        "func": ("#4a4a6e", "#ffffff"),
        "op": ("#f39c12", "#111111"),
        "clear": ("#e74c3c", "#111111"),
        "eq": ("#2ecc71", "#111111"),
    },
    "Light": {
        "bg": "#d5dbe0",
        "screen": "#ffffff",
        "screen_fg": "#212121",
        "sub_fg": "#546e7a",
        "panel": "#ffffff",
        "panel_fg": "#212121",
        "num": ("#ffffff", "#212121"),
        "func": ("#b0bec5", "#212121"),
        "op": ("#ff9800", "#111111"),
        "clear": ("#ef5350", "#111111"),
        "eq": ("#43a047", "#111111"),
    },
    "Ocean": {
        "bg": "#0d2b45",
        "screen": "#16405f",
        "screen_fg": "#e8f6ff",
        "sub_fg": "#8fb8d4",
        "panel": "#16405f",
        "panel_fg": "#e8f6ff",
        "num": ("#1f5a85", "#ffffff"),
        "func": ("#2a7ab0", "#ffffff"),
        "op": ("#00bcd4", "#06222e"),
        "clear": ("#ff6b6b", "#111111"),
        "eq": ("#26c6a0", "#06222e"),
    },
    "Forest": {
        "bg": "#14291c",
        "screen": "#1f3d2a",
        "screen_fg": "#eafbe7",
        "sub_fg": "#9cc5a1",
        "panel": "#1f3d2a",
        "panel_fg": "#eafbe7",
        "num": ("#2d5a3d", "#ffffff"),
        "func": ("#3c7a52", "#ffffff"),
        "op": ("#d4a017", "#14291c"),
        "clear": ("#c0392b", "#ffffff"),
        "eq": ("#7ed957", "#14291c"),
    },
    "Sunset": {
        "bg": "#3b1f2b",
        "screen": "#5a2d3f",
        "screen_fg": "#fff3e0",
        "sub_fg": "#e0b3a0",
        "panel": "#5a2d3f",
        "panel_fg": "#fff3e0",
        "num": ("#7a3b4f", "#ffffff"),
        "func": ("#9c4a5f", "#ffffff"),
        "op": ("#ff8a3d", "#3b1f2b"),
        "clear": ("#e63946", "#111111"),
        "eq": ("#ffc857", "#3b1f2b"),
    },
    "Purple": {
        "bg": "#1a1033",
        "screen": "#2a1b52",
        "screen_fg": "#f3e9ff",
        "sub_fg": "#b9a3e3",
        "panel": "#2a1b52",
        "panel_fg": "#f3e9ff",
        "num": ("#3d2a73", "#ffffff"),
        "func": ("#5b3fa8", "#ffffff"),
        "op": ("#ff4fd8", "#1a1033"),
        "clear": ("#ff5a5f", "#111111"),
        "eq": ("#00e5ff", "#1a1033"),
    },
}

THEME_NAMES = list(THEMES)
theme_index = 0

# ---------- Step 3: Buttons ka layout aur data ----------
BUTTONS = [
    ["sin", "cos", "tan", "log", "ln"],
    ["sqrt", "x^2", "^", "pi", "e"],
    ["(", ")", "n!", "1/x", "C"],
    ["7", "8", "9", "/", "DEL"],
    ["4", "5", "6", "*", "abs"],
    ["1", "2", "3", "-", "+"],
    ["0", ".", "Ans", "%", "="],
]

INSERT = {
    "sin": "sin(",
    "cos": "cos(",
    "tan": "tan(",
    "log": "log(",
    "ln": "ln(",
    "sqrt": "sqrt(",
    "abs": "abs(",
    "n!": "fact(",
    "x^2": "^2",
}

FUNCTION_BUTTONS = ["sin", "cos", "tan", "log", "ln", "sqrt", "x^2", "pi", "e",
                    "n!", "1/x", "(", ")", "Ans", "abs"]

# ---------- Step 4: Math ke helper (scientific kaam) ----------
mode = "DEG"


def to_rad(x):
    if mode == "DEG":
        return math.radians(x)
    return x


def factorial(x):
    if x < 0 or x != int(x):
        raise ValueError("factorial needs a whole number")
    return math.factorial(int(x))


SAFE = {
    "sin": lambda x: math.sin(to_rad(x)),
    "cos": lambda x: math.cos(to_rad(x)),
    "tan": lambda x: math.tan(to_rad(x)),
    "log": math.log10,
    "ln": math.log,
    "sqrt": math.sqrt,
    "fact": factorial,
    "abs": abs,
    "pi": math.pi,
    "e": math.e,
}

# ---------- Step 5: Main window aur Frames ----------
root = tk.Tk()
root.title("Scientific Calculator")

# Mobile (phone/tablet portrait) ya Desktop? Screen ka size dekh kar pata lagate hain
sw = root.winfo_screenwidth()
sh = root.winfo_screenheight()
MOBILE = sw < sh or sw < 900

if not MOBILE:
    root.geometry("720x640")
    root.resizable(True, True)


def F(size, style=""):
    if MOBILE:
        size = -int(size * sw / 360)
    if style:
        return ("Arial", size, style)
    return ("Arial", size)


left = tk.Frame(root)
left.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
if MOBILE:
    right = tk.Frame(left)
    right.grid(row=3, column=0, sticky="nsew", pady=(8, 0))
    right.grid_remove()
else:
    right = tk.Frame(root)
    right.grid(row=0, column=1, sticky="nsew", padx=(0, 10), pady=10)

top = tk.Frame(left)
top.grid(row=0, column=0, sticky="ew")
keys = tk.Frame(left)
keys.grid(row=3, column=0, sticky="nsew", pady=(8, 0))

# ---------- Step 6: Variables (program ki memory) ----------
expression = ""
last_answer = ""
history_open = False
display_var = tk.StringVar()
last_var = tk.StringVar()
all_buttons = []

# ---------- Step 7: Display aur History ke widgets ----------
entry = tk.Entry(
    left,
    textvariable=display_var,
    font=F(28),
    bd=0,
    justify="right",
    state="readonly")
entry.grid(row=2, column=0, sticky="nsew", ipady=14)

last_label = tk.Label(left, textvariable=last_var, font=F(11), anchor="e")
last_label.grid(row=1, column=0, sticky="ew", pady=(8, 0))

hist_title = tk.Label(right, text="History", font=F(13, "bold"))
hist_title.grid(row=0, column=0, sticky="w", pady=(0, 6))
history_box = tk.Listbox(
    right, width=22,
    font=F(12), bd=0,
    highlightthickness=0, activestyle="none",
    exportselection=False)
history_box.grid(row=1, column=0, sticky="nsew")
scrollbar = tk.Scrollbar(right, command=history_box.yview)
history_box.configure(yscrollcommand=scrollbar.set)
scrollbar.grid(row=1, column=1, sticky="ns")


# ---------- Step 8: Functions (calculator ka dimagh) ----------
def press(value):
    global expression
    expression += str(value)
    display_var.set(expression)


def clear():
    global expression
    expression = ""
    display_var.set("")
    last_var.set("")


def backspace():
    global expression
    expression = expression[:-1]
    display_var.set(expression)


def reciprocal():
    global expression
    if expression != "":
        expression = "1/(" + expression + ")"
        display_var.set(expression)


def use_ans():
    if last_answer != "":
        press(last_answer)


def toggle_mode():
    global mode
    if mode == "DEG":
        mode = "RAD"
    else:
        mode = "DEG"
    mode_btn.configure(text=mode)


def clear_history():
    history_box.delete(0, tk.END)


def toggle_history():
    global history_open
    history_open = not history_open
    if history_open:
        keys.grid_remove()
        right.grid()
        history_btn.configure(text="Back")
    else:
        right.grid_remove()
        keys.grid()
        history_btn.configure(text="History")


def use_history(event):
    global expression
    selection = history_box.curselection()
    if selection:
        line = history_box.get(selection[0])
        expression = line.split(" = ")[-1]
        display_var.set(expression)
        if MOBILE and history_open:
            toggle_history()


def calculate():
    global expression, last_answer
    if expression == "":
        return
    try:
        python_expr = expression.replace("^", "**")
        value = eval(python_expr, {"__builtins__": None}, SAFE)
        value = round(value, 10)
        if value == int(value):
            value = int(value)
        result = str(value)
        last_var.set(expression + " =")
        history_box.insert(tk.END, expression + " = " + result)
        history_box.see(tk.END)
        display_var.set(result)
        expression = result
        last_answer = result
    except ZeroDivisionError:
        display_var.set("Cannot divide by 0")
        expression = ""
    except Exception:
        display_var.set("Error")
        expression = ""


def apply_theme():
    name = THEME_NAMES[theme_index]
    t = THEMES[name]
    root.configure(bg=t["bg"])
    for frame in [left, right, top, keys]:
        frame.configure(bg=t["bg"])
    entry.configure(
        bg=t["screen"],
        readonlybackground=t["screen"],
        fg=t["screen_fg"])
    last_label.configure(bg=t["bg"], fg=t["sub_fg"])
    hist_title.configure(bg=t["bg"], fg=t["sub_fg"])
    history_box.configure(
        bg=t["panel"], fg=t["panel_fg"],
        selectbackground=t["op"][0])
    for btn, kind in all_buttons:
        bg, fg = t[kind]
        btn.configure(
            bg=bg, fg=fg,
            activebackground=t["screen"],
            activeforeground=fg)
    theme_btn.configure(text="Theme: " + name)


def change_theme():
    global theme_index
    theme_index = (theme_index + 1) % len(THEME_NAMES)
    apply_theme()


# ---------- Step 9: Buttons banana ----------
def make_button(parent, text, command, kind, row, col, span=1):
    btn = tk.Button(
        parent,
        text=text,
        font=F(13, "bold"),
        bd=0, relief="flat",
        cursor="hand2",
        takefocus=0,
        command=command)
    btn.grid(row=row, column=col, columnspan=span, sticky="nsew", padx=3, pady=3)
    all_buttons.append((btn, kind))
    return btn


def kind_of(text):
    if text in ["C", "DEL"]:
        return "clear"
    if text == "=":
        return "eq"
    if text in ["/", "*", "-", "+", "%", "^"]:
        return "op"
    if text in FUNCTION_BUTTONS:
        return "func"
    return "num"


for r, row in enumerate(BUTTONS):
    for c, text in enumerate(row):
        if text == "C":
            cmd = clear
        elif text == "DEL":
            cmd = backspace
        elif text == "=":
            cmd = calculate
        elif text == "1/x":
            cmd = reciprocal
        elif text == "Ans":
            cmd = use_ans
        else:
            cmd = lambda t=INSERT.get(text, text): press(t)
        make_button(keys, text, cmd, kind_of(text), r, c)

theme_btn = make_button(top, "Theme", change_theme, "func", 0, 0)
mode_btn = make_button(top, "DEG", toggle_mode, "op", 0, 1)
if MOBILE:
    history_btn = make_button(top, "History", toggle_history, "func", 0, 2)
clear_hist_btn = make_button(right, "Clear History", clear_history, "clear", 2, 0, 2)

# ---------- Step 10: Layout ko flexible banana ----------
root.grid_columnconfigure(0, weight=3)
if not MOBILE:
    root.grid_columnconfigure(1, weight=1)
root.grid_rowconfigure(0, weight=1)
left.grid_columnconfigure(0, weight=1)
left.grid_rowconfigure(3, weight=1)
top.grid_columnconfigure(0, weight=3)
top.grid_columnconfigure(1, weight=1)
top.grid_columnconfigure(2, weight=1)
right.grid_columnconfigure(0, weight=1)
right.grid_rowconfigure(1, weight=1)
for i in range(5):
    keys.grid_columnconfigure(i, weight=1, uniform="col")
for i in range(7):
    keys.grid_rowconfigure(i, weight=1, uniform="row")


# ---------- Step 11: Keyboard aur Events ----------
def key_press(event):
    if event.char and event.char in "0123456789.+-*/%^()":
        press(event.char)
    elif event.keysym == "Return":
        calculate()
    elif event.keysym == "BackSpace":
        backspace()
    elif event.keysym == "Escape":
        clear()


root.bind("<Key>", key_press)
history_box.bind("<<ListboxSelect>>", use_history)

# ---------- Step 12: Program shuru karna ----------
apply_theme()
root.mainloop()

