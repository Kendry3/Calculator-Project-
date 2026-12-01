class CalculatorController:
     def __init__(self, model, view):
         self.model = model
         self.view = view

     def button_clicked(self, value):
         if value.isdigit():
             result = self.model.enter_number(value, self.view.get_display_text())
             self.view.update_display(result)

 
         elif value in ["+", "-", "X", "÷"]:
          operator = value

          if operator == "X":
              operator = "*"
          elif operator == "÷":
             operator = "/"
        
          self.model.choose_operator(operator, self.view.get_display_text())
          self.view.update_display("0")

         elif value == "=":
            result = self.model.calculate_result(self.view.get_display_text())
            self.view.update_display(result)

         elif value == "AC":
            result = self.model.clear_all()
            self.view.update_display(result)

         elif value == "+/-":
            result = self.model.change_sign(self.view.get_display_text())
            self.view.update_display(result)

         elif value == "%":
            result = self.model.calculate_percentage(self.view.get_display_text())
            self.view.update_display(result)
         
         elif value == ".":
            result = self.model.enter_decimal(self.view.get_display_text())
            self.view.update_display(result)





      