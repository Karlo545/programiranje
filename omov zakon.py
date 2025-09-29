#Izbornik za kalkulator
print("----------------------")
print("Izbornik za kalkulator")
print("----------------------")
print("1. Izračun napona struje")
print("2. Izračun otpora struje")
print("3. Izračun jakosti struje")
print("4. Izračun jakosti struje")
print("5. Izračun jakosti struje")
print("----------------------")
opcija = int(input(print("Izaberite operaciju (1 / 2 / 3 / 4 / 5)")))
#Struktura grananja 
if opcija == 1:     # == != < > <> >= <=
    Jakost=int(input("Upiši jakost struje: "))
    otpor=int(input("Upiši otpor: "))
    Napon=Jakost*otpor
    print(" napon je ",Napon)
elif opcija == 2:
    napon=int(input("Upiši napon: "))
    otpor=int(input("Upiši otpor: "))
    jakost=napon*otpor
    print(" jakost struje je  ",jakost)
elif opcija == 3:
    Jakost=int(input("Upiši jakost struje: "))
    napon=int(input("Upiši napon: "))
    otpor=Jakost*napon
    print(" otpor je ",otpor) 
elif opcija == 4:
    print("izračun otpora paralelnog spoja otpornika")
    otpornik1=int(input("upisi otpor prvog otpornika"))
    otpornik2=int(input("upisi otpor drugog otpornika"))
    otpor12=(1/otpornik1) + (1/otpornik2)
    print("ukupan otpor je",otpor12,"ohma")
elif opcija == 5:
    print("izračun otpora serijskog spoja otpornika")
    otpornik1=int(input("upisi otpor prvog otpornika"))
    otpornik2=int(input("upisi otpor drugog otpornika"))
    otpor12=otpornik1 + otpornik2
    print("ukupan otpor je",otpor12,"ohma")
else:
    print("pogrešan unos")


#Izračun napona struje
Jakost=int(input("Upiši jakost struje: "))
otpor=int(input("Upiši otpor: "))
Napon=Jakost*otpor
print(" napon je ",Napon)