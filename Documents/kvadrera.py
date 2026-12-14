
tal = [2, 4, 6, 8, 10]

# Kvadrera alla tal med map och lambda
kvadrerade = list(map(lambda x: x ** 2, tal))

# Fråga användaren efter ett gränsvärde
grans = int(input("Ange ett värde: "))

# Filtrera tal som är större än gränsvärdet
resultat = list(filter(lambda x: x > grans, kvadrerade))

print("Kvadrerade tal:", kvadrerade)
print("Tal större än gränsvärdet:", resultat)
