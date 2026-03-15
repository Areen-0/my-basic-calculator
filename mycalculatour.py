import tkinter



class Calculator:
    def __init__(self, main_window):
        self.main_window = main_window
        self.main_window.title("AREEN's Calculator")
        self.main_window.configure(bg='white')
        self.main_window.resizable(False, False)

        self.current_expression = ""

        self.display_entry = tkinter.Entry(
            main_window, font=("Arial", 20), bd=10, insertwidth=4, width=15,
            borderwidth=4, bg='silver', fg='black', justify='left'
        )

        self.display_entry.grid(row=0, column=0, columnspan=4, pady=10, padx=10)
        self.display_entry.insert(0, "0")

        button_labels = [
            '(', ')', 'C', '/',
            '7', '8', '9', '*',
            '4', '5', '6', '-',
            '1', '2', '3', '+',
            '0', '.', '=', '⌫'
        ]

        current_row = 1
        current_column = 0


        for label in button_labels:
            button_command = lambda x=label: self.handle_button_click(x)
            button = tkinter.Button(
                main_window, text=label, bg='#4A2C2C', fg='silver',
                font=("Arial", 14), command=button_command, width=5, height=2
            )
            button.grid(row=current_row, column=current_column, padx=2, pady=2, sticky='nsew')

            current_column += 1
            if current_column > 3:
                current_column = 0
                current_row += 1



    def handle_button_click(self, key):
        if key == '=':
            try:
                result = eval(self.current_expression)
                self.display_entry.delete(0, tkinter.END)
                self.display_entry.insert(tkinter.END, str(result))
                self.current_expression = str(result)
            except:
                self.display_entry.delete(0, tkinter.END)
                self.display_entry.insert(tkinter.END, "Error")
                self.current_expression = ""
        elif key == 'C':
            self.current_expression = ""
            self.display_entry.delete(0, tkinter.END)
            self.display_entry.insert(tkinter.END, "0")
        elif key == '⌫':
            self.current_expression = self.current_expression[:-1]
            self.display_entry.delete(0, tkinter.END)
            self.display_entry.insert(tkinter.END, self.current_expression if self.current_expression else "0")
        else:
            self.current_expression += str(key)
            self.display_entry.delete(0, tkinter.END)
            self.display_entry.insert(tkinter.END, self.current_expression)

if __name__ == "__main__":
    main_window = tkinter.Tk()
    app = Calculator(main_window)

    main_window.mainloop()