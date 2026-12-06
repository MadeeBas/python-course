def kontrollera_siffror(dividend,divisor):
    if dividend.isdigit() and divisor.isdigit():
        return True
    else:
        return False
def division(number1,number2):
    resultat = number1 / number2
    print("your answer is:",resultat)

number1 = input("write your dividend:")
number2 = input("Write your divisor:")
resultat = kontrollera_siffror(number1,number2)
if resultat == True:
 number1 = int(number1)
 number2 = int(number2)
else:
 print("invalid input")
 if number2 !=0:
    division(number1, number2)
 else:
    print("Error")
