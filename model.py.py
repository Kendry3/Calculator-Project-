class CalculatorModel:
    def __init__(self):
          self.A = "0"
          self.operator = None
          self.B = None

    def clear_all(self):
          self.A = "0"
          self.operator = None
          self.B = None
          return "0"

    def remove_zero_decimal(self, num):
        num = round(num, 2)
        if num % 1 == 0:
            return str(int(num))
        else:
            return str(num)

    def calculate_result(self, current_display_text):
        if self.operator is None:
           return current_display_text
        
        self.B = current_display_text

        num1 = float(self.A)
        num2 = float(self.B)

        if self.operator == "+":
                 result = num1 + num2
        elif self.operator == "-":
                 result = num1 - num2
        elif self.operator == "*":
                 result = num1 * num2
        elif self.operator == "/":
                 if num2 == 0:
                      return "Error"
                 result = num1 / num2
        else:
                 return current_display_text
        output = self.remove_zero_decimal(result)
        self.clear_all()
        return output 
    
    def enter_number(self, number, current_display_text):
        if current_display_text == "0":
            return number
        else:
            return current_display_text + number
        
    def choose_operator(self, operator, current_display_text):
        self.A = current_display_text
        self.operator = operator
        self.B = None

    def enter_decimal(self, current_display_text):
        if "." not in current_display_text:
            return current_display_text + "."
        else:
            return current_display_text

    def change_sign(self, current_display_text):
        if current_display_text.startswith("-"):
            return current_display_text[1:]
        else:
            return "-" + current_display_text

    def calculate_percentage(self, current_display_text):
        num = float(current_display_text)
        percentage = num / 100
        return self.remove_zero_decimal(percentage)


    
        


