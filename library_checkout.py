PATAKARAN_DELCASTILLO = (3, 14)

def hanapin_ang_aklat(listahan_louise, pamagat_louise):
    for aklat in listahan_louise:
        
        if aklat[0].lower() == pamagat_louise.lower():
            return aklat
    return None 

class Library:
    def __init__(self):
        self.mga_aklat_delcastillo = []    
        self.mga_hiniram_louise = []        

    def magdagdag_ng_aklat(self, pamagat_louise, may_akda_louise):
        aklat_delcastillo = (pamagat_louise, may_akda_louise)   
        self.mga_aklat_delcastillo.append(aklat_delcastillo)

    def humiram(self, pamagat_louise):
        if len(self.mga_hiniram_louise) >= PATAKARAN_DELCASTILLO[0]:
            print(f"Naabot mo na ang limit na {PATAKARAN_DELCASTILLO[0]} aklat.")
            return

        aklat_delcastillo = hanapin_ang_aklat(self.mga_aklat_delcastillo, pamagat_louise)

        if aklat_delcastillo is None:
            print("Hindi nahanap ang aklat o nahiram na.")
        else:
            self.mga_aklat_delcastillo.remove(aklat_delcastillo)
            self.mga_hiniram_louise.append(aklat_delcastillo)
            print(f"Nahiram: '{aklat_delcastillo[0]}' ni {aklat_delcastillo[1]}.")

    def ipakita_ang_status(self):
        print("\n--- Status ng Library ---")
        print(f"Patakaran: Max {PATAKARAN_DELCASTILLO[0]} aklat bawat session | "
              f"{PATAKARAN_DELCASTILLO[1]}-araw na hiram")

        print("Mga available na aklat:")
        if len(self.mga_aklat_delcastillo) == 0:
            print("  (wala na)")
        for aklat in self.mga_aklat_delcastillo:
            print(f"  - {aklat[0]} ({aklat[1]})")

        print("Mga hiniram ngayong session:")
        if len(self.mga_hiniram_louise) == 0:
            print("  (wala pa)")
        for aklat in self.mga_hiniram_louise:
            print(f"  - {aklat[0]} ({aklat[1]})")

def main():
    library_delcastillo = Library()
    while True:
        try:
            bilang_louise = int(input("Ilang aklat ang idadagdag sa catalog? "))
            if bilang_louise > 0:
                break
            print("Dapat at least 1.")
        except ValueError:
            print("Buong numero lang po ang ilagay.")

    for numero in range(1, bilang_louise + 1):
        pamagat_louise = input(f"Aklat #{numero} pamagat: ")
        may_akda_louise = input(f"Aklat #{numero} may-akda: ")
        library_delcastillo.magdagdag_ng_aklat(pamagat_louise, may_akda_louise)

    while True:
        hiram_louise = input("\nIlagay ang pamagat ng aklat na hihiramin (o i-type ang 'tapos'): ")

        if hiram_louise.strip().lower() == "tapos":
            break
            
        library_delcastillo.humiram(hiram_louise.strip())

    library_delcastillo.ipakita_ang_status()

if __name__ == "__main__":
    main()