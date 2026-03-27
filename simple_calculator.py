import tkinter as tk
root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.config(bg="#1e1e2f")
expression = ""
def press(num):
    global expression
    expression += str(num)
    equation.set(expression)
def equalpress():
    global expression
    try:
        result = str(eval(expression))
        equation.set(result)
        expression = result
    except:
        equation.set("Error")
        expression = ""
def clear():
    global expression
    expression = ""
    equation.set("")
equation = tk.StringVar()
display = tk.Entry(
    root,
    textvariable=equation,
    font=("Arial", 20),
    bd=5,
    relief="ridge",
    justify="right",
    bg="#2b2b3c",
    fg="white"
)
display.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)
frame = tk.Frame(root, bg="#1e1e2f")
frame.pack()
btn_color = "#3b3b5c"
operator_color = "#7209b7"
equal_color = "#06d6a0"
clear_color = "#ef476f"
buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3)
]
for (text, row, col) in buttons:
    if text == "=":
        btn = tk.Button(frame, text=text, width=5, height=2,
                        bg=equal_color, fg="white",
                        command=equalpress)
    else:
        btn = tk.Button(frame, text=text, width=5, height=2,
                        bg=btn_color if text.isdigit() or text == '.' else operator_color,
                        fg="white",
                        command=lambda t=text: press(t))

    btn.grid(row=row, column=col, padx=5, pady=5)
clear_btn = tk.Button(root, text="Clear", width=20, height=2,
                      bg=clear_color, fg="white",
                      command=clear)
clear_btn.pack(pady=10)
root.mainloop()
