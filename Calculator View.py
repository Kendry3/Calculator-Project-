


class CalculatorView:
    def __init__(self):
        self.root = tkinter.Tk()
        self.root.title("Calculator")

        self.display = tkinter.Entry(self.root, width=20, font=("Arial", 24), justify="right")
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)
        self.display.insert(0, "0")

        def get_display_text():
            return self.display.get()

        def update_display_value(self, value):
            self.display.delete(0, "end")
            self.display.insert(0, value)

            def create_button(self, button_value, controller):
                for row_index, row in enumerate(button_values):
                    for column_index, value in enumerate(row):
                        button = tkinter.Button(self.root, text=value, width=5, height=2, font=("Arial", 18),
                                                command=lambda v=value: controller.button_clicked(v))
                        button.grid(row=row_index + 1, column=column_index, padx=5, pady=5, sticky="nsew")


            
