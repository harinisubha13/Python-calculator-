import tkinter as tk

def click(value):
    current = display.get()
    display.delete(0, tk.END)
    display.insert(tk.END, current + str(value))

def clear():
    display.delete(0, tk.END)

def calculate():
    try:
        result = eval(display.get())
        display.delete(0, tk.END)
        display.insert(tk.END, result)
    except:
        display.delete(0, tk.END)
        display.insert(tk.END, "Error")

root = tk.Tk()
root.title("Modern Calculator")
root.geometry("340x500")
root.configure(bg="#1E1E1E")
root.resizable(False, False)

display = tk.Entry(
    root,
    font=("Arial", 24),
    bd=5,
    relief="flat",
    justify="right",
    bg="#2D2D2D",
    fg="white",
    insertbackground="white"
)
display.grid(row=0, column=0, columnspan=4, padx=10, pady=15, sticky="nsew", ipady=15)

buttons = [
    ["7","8","9","/"],
    ["4","5","6","*"],
    ["1","2","3","-"],
    ["C","0","=","+"]
]

for i, row in enumerate(buttons):
    for j, text in enumerate(row):

        bg = "#3A3A3A"
        fg = "white"

        if text in ["+", "-", "*", "/"]:
            bg = "#FF9800"

        if text == "=":
            bg = "#2196F3"

        if text == "C":
            bg = "#E53935"

        if text == "=":
            command = calculate
        elif text == "C":
            command = clear
        else:
            command = lambda t=text: click(t)

        button = tk.Button(
            root,
            text=text,
            font=("Arial", 18, "bold"),
            bg=bg,
            fg=fg,
            activebackground="#616161",
            activeforeground="white",
            bd=0,
            width=5,
            height=2,
            command=command
        )

        button.grid(row=i+1, column=j, padx=6, pady=6, sticky="nsew")

for i in range(4):
    root.grid_columnconfigure(i, weight=1)

for i in range(5):
    root.grid_rowconfigure(i, weight=1)

root.mainloop()
