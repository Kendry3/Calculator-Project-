import tkinter 
import math 
#Buttons for Calculator
button_values = [
  ["AC", "+/-", "%", "÷"],
  ["7", "8", "9", "x"],
  ["4", "5", "6", "-"],
  ["1", "2", "3", "+"],
  ["0", ".", "√", "="]
]

#rows for buttons
row1_symbols = ["÷", "x", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]
row2_symbols = ["9", "6", "3" ,"√"]
bottom_symbols = ["0", ".", "="]
row3_symbols = ["8", "5", "2"]

row_count = len(button_values) #5 rows
column_count = len(button_values[0]) #4 columns

#color of layout Calculator
color_light_gray = "#D4D4D2"
color_black = "#1C1C1C"
color_dark_gray = "#505050"
color_orange = "#FF9500"
color_white = "white"

#window setup
window = tkinter.Tk() #create the window
window.title("Calculator")
window.resizable(False, False) #User cannot change size of window

frame = tkinter.Frame(window) #Frame inside window
label = tkinter.Label(frame, text="0", font=("Times New Roman", 45), background=color_black, foreground=color_white, anchor="e", width=column_count) #The little label where you can type in numbers

label.grid(row=0, column=0, columnspan=column_count, sticky="nsew") #to see label 
#Creating Format of Calculator
for row in range(row_count): #repeat set of actions one time for every row
  for column in range(column_count): #tells the amount of columns and when to start and end
    value = button_values[row][column] 
    button = tkinter.Button(frame, text=value, font=("Times New Roman", 30), 
                        width=column_count-1, height=1, 
                        command=lambda value=value: button_clicked(value))
    if value in top_symbols: #Creating the color for the Calculator
      button.config(foreground=color_black, background=color_light_gray)
    elif value in row1_symbols:
      button.config(foreground=color_white, background=color_orange)
    else: 
      button.config(foreground=color_white, background=color_dark_gray)
      
    button.grid(row=row+1, column=column)


  
frame.pack() #to see frame

#A+B, A-B, A*B, A/B
A = "0"
operator = None
B = None

def clear_all(): #Updating varubles outside of function
  global A, B, operator
  A = "0"
  operator = None
  B = None
  label["text"] = "0" #update display

def remove_zero_decimal(num):
  num = round(num, 2) #round to 2 decimal places
  if num % 1 == 0:
    num = int(num)
  return str(num)  

def button_clicked(value):
  print("Button pressed:", value)
  global  A, B, operator

  
  if value == "=":
      if A is not None and operator is not None:
        B = label["text"]
        numA = float(A)
        numB = float(B)

        if operator == "+":
          label["text"] = remove_zero_decimal(numA + numB)

        elif  operator == "-":
          label["text"] = remove_zero_decimal(numA - numB)

        elif  operator == "x":
          label["text"] = remove_zero_decimal(numA * numB)

        elif operator == "÷": 
          if numB != 0:
            label["text"] = remove_zero_decimal(numA / numB)
          else:
            label["text"] = "Error"

      A = None
      B = None
      operator = None
    
  elif value in "+-x÷":
    if operator is None: #if none we update A
        A = label["text"]
        label["text"] = "0"
        B = "0"
        operator = value
        
  elif value in top_symbols: 
    if value == "AC":
      clear_all()
     
      
    elif value == "+/-":
      result = float(label["text"]) * -1
      label["text"] = remove_zero_decimal(result)
      
    elif value == "%":
      result = float(label["text"]) / 100
      label["text"] = remove_zero_decimal(result)
      
  elif value == "√":
      if float(label["text"]) >= 0:
        result = math.sqrt(float(label["text"]))
        label["text"] = remove_zero_decimal(result)
      else: 
        label["text"] = "Error"
   
  else:  #digits or decimal place or square root
    if value == ".": 
      if value not in label["text"]:
        label["text"] += value
      
      
    elif value in "0123456789":
      if label["text"] == "0": 
        label["text"] = value #replace 0
      else: 
        label["text"] += value #append digit
     


  #center the window
  window.update() #update window the new size dimensions
  window_width = window.winfo_width()
  window_height = window.winfo_height()
  screen_width = window.winfo_screenwidth()
  screen_height = window.winfo_screenheight()

  window_x = int((screen_width/2) - (window_width/2))
  window_y = int((screen_height/2) - (window_height/2))

  #format "(w)x(h)+(x)+(y)"
  window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")
window.mainloop()
