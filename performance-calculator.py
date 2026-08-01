calculation = ""

while True:
    calculation = input("Enter your calculation. ")
    if calculation == "exit" or calculation == "quit":
        break
    else:
        print(eval(calculation))
    