import tkinter as tk


def append_value(value):
        current = display_var.get()
        display_var.set(current + value)


def clear_display():
        display_var.set("")


def calculate_result():
        expression = display_var.get()

        try:
                result = eval(expression, {"__builtins__": {}}, {})
                display_var.set(str(result))
        except ZeroDivisionError:
                display_var.set("Cannot divide by 0")
        except Exception:
                display_var.set("Error")


root = tk.Tk()
root.title("Simple Calculator")
root.configure(bg="#f2f2f2", padx=12, pady=12)
root.resizable(False, False)

display_var = tk.StringVar()

display = tk.Entry(
        root,
        textvariable=display_var,
        font=("Segoe UI", 20),
        justify="right",
        state="readonly",
        readonlybackground="white",
        width=14,
        bd=0,
)
display.grid(row=0, column=0, columnspan=4, pady=(0, 12), ipady=12, sticky="nsew")

buttons = [
        ("7", 1, 0),
        ("8", 1, 1),
        ("9", 1, 2),
        ("/", 1, 3),
        ("4", 2, 0),
        ("5", 2, 1),
        ("6", 2, 2),
        ("*", 2, 3),
        ("1", 3, 0),
        ("2", 3, 1),
        ("3", 3, 2),
        ("-", 3, 3),
        ("0", 4, 0),
        (".", 4, 1),
        ("C", 4, 2),
        ("+", 4, 3),
]

for text, row, column in buttons:
        if text == "C":
                command = clear_display
        else:
                command = lambda value=text: append_value(value)

        button = tk.Button(
                root,
                text=text,
                font=("Segoe UI", 16),
                width=4,
                height=2,
                bg="#ffffff",
                relief="flat",
                command=command,
        )
        button.grid(row=row, column=column, padx=4, pady=4, sticky="nsew")

equals_button = tk.Button(
        root,
        text="=",
        font=("Segoe UI", 16),
        bg="#d9ead3",
        relief="flat",
        command=calculate_result,
)
equals_button.grid(row=5, column=0, columnspan=4, padx=4, pady=(8, 4), sticky="nsew")

for index in range(4):
        root.grid_columnconfigure(index, weight=1)

root.mainloop()
