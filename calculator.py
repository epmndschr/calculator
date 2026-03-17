import tkinter as tk


def press(value):
    current = entry_var.get()
    entry_var.set(current + str(value))

def clear():
    entry_var.set("")

def backspace():
    current = entry_var.get()
    entry_var.set(current[:-1])

def calculate():
    expression = entry_var.get()

    try:
        expression = expression.replace("×", "*").replace("÷", "/")
        result = eval(expression)
        entry_var.set(str(result))
    except ZeroDivisionError:
        entry_var.set("Error")
    except:
        entry_var.set("Invalid")


root = tk.Tk()
root.title("Aesthetic Calculator")
root.geometry("360x540")
root.resizable(False, False)
root.configure(bg="#0f172a")  # dark blue-gray


entry_var = tk.StringVar()

display = tk.Entry(
    root,
    textvariable=entry_var,
    font=("Segoe UI", 24, "bold"),
    bd=0,
    bg="#1e293b",
    fg="#f8fafc",
    insertbackground="white",
    justify="right"
)
display.place(x=20, y=30, width=320, height=70)

btn_font = ("Segoe UI", 16, "bold")

def make_button(text, x, y, w, h, bg, fg, command):
    btn = tk.Button(
        root,
        text=text,
        font=btn_font,
        bd=0,
        bg=bg,
        fg=fg,
        activebackground=bg,
        activeforeground=fg,
        cursor="hand2",
        command=command
    )
    btn.place(x=x, y=y, width=w, height=h)
    return btn

num_bg = "#334155"
op_bg = "#7c3aed"
eq_bg = "#06b6d4"
top_bg = "#475569"
text_fg = "#f8fafc"


buttons = [
    ("C",   20, 130, 70, 60, top_bg, text_fg, clear),
    ("⌫",  100, 130, 70, 60, top_bg, text_fg, backspace),
    ("%",  180, 130, 70, 60, op_bg, text_fg, lambda: press("%")),
    ("÷",  260, 130, 70, 60, op_bg, text_fg, lambda: press("÷")),

    ("7",   20, 200, 70, 60, num_bg, text_fg, lambda: press("7")),
    ("8",  100, 200, 70, 60, num_bg, text_fg, lambda: press("8")),
    ("9",  180, 200, 70, 60, num_bg, text_fg, lambda: press("9")),
    ("×",  260, 200, 70, 60, op_bg, text_fg, lambda: press("×")),

    ("4",   20, 270, 70, 60, num_bg, text_fg, lambda: press("4")),
    ("5",  100, 270, 70, 60, num_bg, text_fg, lambda: press("5")),
    ("6",  180, 270, 70, 60, num_bg, text_fg, lambda: press("6")),
    ("-",  260, 270, 70, 60, op_bg, text_fg, lambda: press("-")),

    ("1",   20, 340, 70, 60, num_bg, text_fg, lambda: press("1")),
    ("2",  100, 340, 70, 60, num_bg, text_fg, lambda: press("2")),
    ("3",  180, 340, 70, 60, num_bg, text_fg, lambda: press("3")),
    ("+",  260, 340, 70, 60, op_bg, text_fg, lambda: press("+")),

    ("0",   20, 410, 150, 60, num_bg, text_fg, lambda: press("0")),
    (".",  180, 410, 70, 60, num_bg, text_fg, lambda: press(".")),
    ("=",  260, 410, 70, 60, eq_bg, text_fg, calculate),
]

for text, x, y, w, h, bg, fg, cmd in buttons:
    make_button(text, x, y, w, h, bg, fg, cmd)


footer = tk.Label(
    root,
    text="Minimal Aesthetic Calculator",
    font=("Segoe UI", 10),
    bg="#0f172a",
    fg="#94a3b8"
)
footer.place(x=95, y=500)

root.mainloop()