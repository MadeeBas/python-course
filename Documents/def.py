def addition_tal(number1,number2):
  resultat = number1 + number2
  print("Sum of your number:", resultat)


def subtraction_tal(number1, number2):
   resultat = number1 - number2
   print("Difference of your numbers are:", resultat)


def multiplication_tal(number1, number2):
  resultat = number1 * number2
  print("Product of your numbers are:", resultat)


def division_tal(number1, number2):
  if number2 == 0:
    print("Division is not possible")
  else:
    resultat = number1 / number2
    print("valid input", resultat)

number1 = float(input("Write your first number:"))
number2 = float(input("Write our seconf number:"))
operation = input("What operation do you want (+,-,*,/)?")
if operation == "+":
 addition_tal(number1,number2)

elif operation == "-":
 subtraction_tal(number1, number2)

elif operation == "/":
 division_tal(number1, number2)

elif operation == "*":
 multiplication_tal(number1,number2)
else:
 print("invalid choice") 


  



