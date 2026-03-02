from util.calcule import distanta_manuala, distanta_scipy

if __name__ == "__main__":

    # Citirea datelor din fișier (Cerința 4.B)

    with open("date.txt", "r") as f:

        linii = f.readlines()

    

    # Transformarea textului în liste de numere (vectori)

    vector1 = [float(x) for x in linii[0].strip().split(",")]

    vector2 = [float(x) for x in linii[1].strip().split(",")]

    # Calculul și afișarea rezultatelor

    rezultat_manual = distanta_manuala(vector1, vector2)

    rezultat_scipy = distanta_scipy(vector1, vector2)

    print(f"Distanța Manhattan (Manual): {rezultat_manual}")

    print(f"Distanța Manhattan (SciPy): {rezultat_scipy}")

