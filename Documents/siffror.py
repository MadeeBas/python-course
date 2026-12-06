def kontrollera_siffror(tal,maxvärde):
       if tal.isdigit() and maxvärde.isdigit():
         return True
       else:
         return False
def tabell(tal,maxvärde):
    for nummer in range(1,maxvärde + 1):
        resultat = tal * nummer
        print (tal,"x", nummer, "=",resultat)

tal = input("Skriv ditt number:")
maxvärde =input("Till vilket maxvärde vill du multiplicera:")
resultat = kontrollera_siffror(tal,maxvärde)

if resultat == True:
    print("Giltigt tal")
    tal = int(tal)
    maxvärde = int(maxvärde)
    tabell(tal,maxvärde)
else:
    print("Ogiltigt tal")
