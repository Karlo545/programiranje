#pretvaranje mjernih jedinica
while True:
    print("----------------------")
    print("pretvarač mjernih jedinica")
    print("----------------------")
    print("1. Volti(V) u miliVolte(mV)")
    print("2. Ohmi(Ω) u kiloOhmi(kΩ)")
    print("3. Amperi(A) u miliAmperi(mA)")
    print("0. prekid programa")
    print("----------------------")
    opcija = int(input("Izaberite operaciju (1/2/3/0)"))

    if opcija == 1:
        volti = float(input("Unesite vrijednost u Voltima (V): "))
        miliVolti = volti * 1000
        print(f"{volti} V je {miliVolti} mV")

    elif opcija == 2:
        ohmi = float(input("Unesite vrijednost u Ohmima (Ω): "))
        kiloOhmi = ohmi / 1000
        print(f"{ohmi} Ω je {kiloOhmi} kΩ")

    elif opcija == 3:
        amperi = float(input("Unesite vrijednost u Amperima (A): "))
        miliAmperi = amperi * 1000
        print(f"{amperi} A je {miliAmperi} mA")

    elif opcija == 0:
        print("Prekid programa, hvala na korištenju.")
        break
    else:
        print("Pogrešan unos, pokušajte ponovno.")
