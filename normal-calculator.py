calculation = input("Enter your calculation. ")

counter = 0
number1 = ""
number2 = ""
turn = "num1"
action = ""

while counter < len(calculation):
    if calculation[counter] == "1" and turn == "num1":
        number1 += "1"
        counter += 1
    elif calculation[counter] == "2" and turn == "num1":
        number1 += "2"
        counter += 1
    elif calculation[counter] == "3" and turn == "num1":
        number1 += "3"
        counter += 1
    elif calculation[counter] == "4" and turn == "num1":
        number1 += "4"
        counter += 1
    elif calculation[counter] == "5" and turn == "num1":
        number1 += "5"
        counter += 1
    elif calculation[counter] == "6" and turn == "num1":
        number1 += "6"
        counter += 1
    elif calculation[counter] == "7" and turn == "num1":
        number1 += "7"
        counter += 1
    elif calculation[counter] == "8" and turn == "num1":
        number1 += "8"
        counter += 1
    elif calculation[counter] == "9" and turn == "num1":
        number1 += "9"
        counter += 1
    elif calculation[counter] == "0" and turn == "num1":
        number1 += "0"
        counter += 1
    elif calculation[counter] == "+":
        turn = "num2"
        counter += 1
        action = "+"
    elif calculation[counter] == "-":
        turn = "num2"
        counter += 1
        action = "-"
    elif calculation[counter] == "*":
        turn = "num2"
        counter += 1
        action = "*"
    elif calculation[counter] == "/":
        turn = "num2"
        counter += 1
        action = "/"
    elif calculation[counter] == "1" and turn == "num2":
        number2 += "1"
        counter += 1
    elif calculation[counter] == "2" and turn == "num2":
        number2 += "2"
        counter += 1
    elif calculation[counter] == "3" and turn == "num2":
        number2 += "3"
        counter += 1
    elif calculation[counter] == "4" and turn == "num2":
        number2 += "4"
        counter += 1
    elif calculation[counter] == "5" and turn == "num2":
        number2 += "5"
        counter += 1
    elif calculation[counter] == "6" and turn == "num2":
        number2 += "6"
        counter += 1
    elif calculation[counter] == "7" and turn == "num2":
        number2 += "7"
        counter += 1
    elif calculation[counter] == "8" and turn == "num2":
        number2 += "8"
        counter += 1
    elif calculation[counter] == "9" and turn == "num2":
        number2 += "9"
        counter += 1
    elif calculation[counter] == "0" and turn == "num2":
        number2 += "0"
        counter += 1
    else:
        counter += 1

if action == "*":
    answer = float(number1) * float(number2)
    print(answer)
elif action == "+":
    answer = float(number1) + float(number2)
    print(answer)
elif action == "/":
    answer = float(number1) / float(number2)
    print(answer)
elif action == "-":
    answer = float(number1) - float(number2)
    print(answer)