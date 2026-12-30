from CALCULATOR import calculator_ver3
import customtkinter as ctk

# boys and girls , gentlemen and gentlewomen get ready , for the long awaited ... G.U.I🎉🎉🎉.

ctk.FontManager.load_font("digital-7 (mono).ttf")

app = ctk.CTk()
app.title("MUSTAFA'S CALCULATOR")
app.geometry("1024x768")
app.configure(fg_color="#FFFFFF")
container = ctk.CTkFrame(app, fg_color="transparent")
container.pack(fill="both", expand=True, padx=64, pady=64)
container.grid_columnconfigure(0, weight=1)
container.grid_columnconfigure(1, weight=2)
container.grid_rowconfigure(0, weight=1)
l_container = ctk.CTkFrame(container, fg_color="transparent")
l_container.grid(row=0, column=0, sticky='nsew', padx=(0, 8))
r_container = ctk.CTkFrame(container, fg_color="#2E2D2D")
r_container.grid(row=0, column=1, sticky="nsew", padx=(8, 0))
l_container.grid_columnconfigure(0, weight=1)
l_container.grid_rowconfigure(0, weight=1)
text_l_container = ctk.CTkLabel(master=l_container, text="ERROR MESSAGES APPEAR HERE", text_color="#FF0000", font=(
    'Consolas', 18, 'bold'), justify='center', anchor='center', wraplength=260)
text_l_container.grid(row=0, column=0, sticky='ew', padx=16, pady=16)
r_container.grid_columnconfigure(0, weight=1)
r_container.grid_rowconfigure(0, weight=1)
r_container.grid_rowconfigure(1, weight=3)
text_r_container = ctk.CTkLabel(master=r_container, text="", text_color="#E8E8E8", font=(
    'Digital-7 Mono', 44), justify='center', anchor='e')
text_r_container.grid(row=0, column=0, sticky='nsew', padx=16, pady=(16, 10))
keypad = ctk.CTkFrame(master=r_container, fg_color='transparent')
keypad.grid(row=1, column=0, sticky='nsew', padx=3, pady=3)

# creating 6 rows and 4 columns for keypad
col = 0
row = 0
while True:
    if col <= 3:
        keypad.grid_columnconfigure(col, weight=1)
        col += 1
    if row <= 5:
        keypad.grid_rowconfigure(row, weight=1)
        row += 1
    if row > 5 and col > 3:
        break

# the list below shows info on each key in format of ( cloumn,row,label,span  )

keypad_matrix = [
    (0, 0, 'DEL', 1), (1, 0, '(', 1), (2, 0, ')', 1), (3, 0, '/', 1),
    (0, 1, '7', 1), (1, 1, '8', 1), (2, 1, '9', 1), (3, 1, '*', 1),
    (0, 2, '4', 1), (1, 2, '5', 1), (2, 2, '6', 1), (3, 2, '-', 1),
    (0, 3, '1', 1), (1, 3, '2', 1), (2, 3, '3', 1), (3, 3, '^', 1),
    (0, 4, '0', 1), (1, 4, '.', 1), (2, 4, 'ANS', 1), (3, 4, '+', 1),
    (0, 5, '=', 4)
]

# efficiency at it's PEAK

buttons = {}
for i, _ in enumerate(keypad_matrix):
    buttons[keypad_matrix[i][2]] = ctk.CTkButton(
        master=keypad, text=keypad_matrix[i][2],)
    buttons[keypad_matrix[i][2]].grid(row=keypad_matrix[i][1], column=keypad_matrix[i]
                                      [0], columnspan=keypad_matrix[i][3], sticky='nsew', padx=2, pady=2)

# designer boy here ready to get colorful boys?


def designer(label):
    if label in ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '.']:
        buttons[label].configure(text_color="#424242", fg_color="#fff94e", border_width=2, border_color="#d8e219", font=(
            'Consolas', 20, 'bold'), corner_radius=1, hover_color="#c8de01")
    elif label in ['+', '-', '/', '*', '^', '(', ')']:
        buttons[label].configure(text_color="#424242", fg_color="#2cdff7", border_width=2, border_color="#18c0de", font=(
            'Consolas', 20, 'bold'), corner_radius=1, hover_color="#009adc")
    else:
        buttons[label].configure(text_color="#424242", fg_color="#00ff26", border_width=2, border_color="#0fd41c", font=(
            'Consolas', 20, 'bold'), corner_radius=1, hover_color="#009b05")


expr = ""
ans = ""
error = False


def DEL(exprD):
    if len(exprD) > 1:
        exprD = exprD[:-1]
    else:
        exprD = ''
    return exprD


def functionality(label):
    global expr, ans, error
    if label == 'DEL':
        expr = DEL(expr)
        text_r_container.configure(text=expr)

    elif label == '=':
        try:
            ans = calculator_ver3(expr)
            expr = ''
            text_r_container.configure(text=ans)
            error = False
            text_l_container.configure(text="ERROR MESSAGES APPEAR HERE")
        except Exception as err:
            error = True
            text_l_container.configure(text=str(err))
    elif label == 'ANS':
        expr += str(ans)
        text_r_container.configure(text=expr)
    else:
        expr += label
        text_r_container.configure(text=expr)


# time to go through the anti depression factory

for label in buttons:
    designer(label=label)
    buttons[label].configure(command=lambda s=label: functionality(s))


app.mainloop()
