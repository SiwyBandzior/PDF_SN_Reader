import pdfplumber
import re

def wyciagnij_sn_z_faktury(sciezka_do_pdf):
    print(f"Otwieranie pliku: {sciezka_do_pdf}...\n")

    try:
        with pdfplumber.open(sciezka_do_pdf) as pdf:
            pierwsza_strona = pdf.pages[0]

            teskt_z_faktury = pierwsza_strona.extract_text()

            print("--- ODCZYTANY TEKST Z PDF (Początek) ---")
            print(teskt_z_faktury)
            print("--- ODCZYTANY TEKST Z PDF (Koniec) ---\n")

            wrzozec = r'\b[A-Z0-9]{6,20}\b'
            znalezione_ciagi = re.findall(wrzozec, teskt_z_faktury)

            if znalezione_ciagi:
                unikalne_numery = list(set(znalezione_ciagi))
                print(f"SUKCES! Znaleziono potencjalne numery: {unikalne_numery}")
                return unikalne_numery
            else:
                print("BŁAD: Nie znaleziono żadnych ciągów przypominających numer seryjny")
                return []

    except Exception as e:
        print(f"Wystąpił błąd przy czytaniu pdf: {e}")
        return []



if __name__ == "__main__":
    nazwa_pliku = "faktura_testowa.pdf"
    potencjalne_numery = wyciagnij_sn_z_faktury(nazwa_pliku)
    
