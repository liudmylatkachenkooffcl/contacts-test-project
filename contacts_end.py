import os
import sirch1

# --- SEKCJA Z FUNKCJAMI ---

def get_filename(): #nazwa pliku, dodaje .txt
    fn_input = input("Enter file name (without extension): ")
    return f"{fn_input}.txt"

def load_contacts(filename):
    ret_dict = {} #return dictionary
    try:
        with open(filename, 'r') as readhand:
            for line in readhand:
                line = line.strip() # Usuwamy białe znaki i entery
                if not line or line.find("/") == -1:
                    continue
                # Spodziewany format w pliku: Numer/Imie/Nazwisko
                parts = line.split('/')
                if len(parts) >= 3:
                    sname_tup = (parts[1], parts[2]) 
                    ret_dict[sname_tup] = parts[0]
    except FileNotFoundError:
        print(f"File '{filename}' not found.")
    return ret_dict

def merge_dicts(source_dict, target_dict):
    for key, value in source_dict.items():
        target_dict[key] = value
    return target_dict

def save_contacts(filename, contacts_dict):
    with open(filename, 'w') as savehand:
        # Zapisujemy w formacie kompatybilnym z load_contacts
        for (name, surname), num in contacts_dict.items():
            savehand.write(f"{num}/{name}/{surname}\n")
    
    sirch1.clear_from_duplicates(filename)


# --- SEKCJA MAIN ---

#FORMAT ZAPISU KONTAKTÓW: phone_number/Name/Surname


def main():
    db_file = "telbook.txt"
    
    # Tworzenie pliku, jeśli nie istnieje na starcie
    if not os.path.exists(db_file):
        with open(db_file, "w") as f:
            pass
            
    # Wczytanie kontaktów z głównego pliku
    end_dict = load_contacts(db_file)
    
    while True:
        print("\n--- Telephone book app ---")
        print("1 - Add a contact manually")
        print("2 - Import contacts from file")
        print("3 - Search for contact")
        print("0 - Exit")
        
        # Error handling dla inputu menu
        try:
            opt = int(input("Choose an option: "))
        except ValueError:
            print("Error: Please enter a valid number.")
            continue

        match opt:
            case 1:
                while True:
                    name = input('Enter a name (or "done" to finish): ')
                    
                    if name.lower() == "done":
                        break
                
                    surname = input('Enter a surname: ')
                    tel_num = input('Enter a number: ')
                    
                    ns_tuple = (name, surname)
                    end_dict[ns_tuple] = tel_num
                    print(f"Added: {name} {surname} - {tel_num}")
                save_contacts(db_file, end_dict)

            case 2:
                filename2 = get_filename()
                app_dict = load_contacts(filename2)
                if app_dict:
                    merge_dicts(app_dict, end_dict)
                    save_contacts(db_file, end_dict)
                    print(f"Successfully imported contacts from {filename2}")

            case 3:
                # Tutaj dodasz opcję redakcji (Twój cel rozwojowy #3)
                sirch1.search_from_file('telbook.txt')
                            
            case 0:
                print("Saving and exiting. Goodbye!")
                break

            case _:
                print("Error: there's no such option. Please, check menu one more time.")

    # Zapis przy wyjściu z pętli (0)
    save_contacts(db_file, end_dict)
    
    print("\nFinal dictionary for debugging:")
    print(end_dict)

if __name__ == "__main__":
    main()


'''
Co wyniosłam z tej poprawki:
1.) Lepiej dziel funkcje na pliki. Ale też nie przesadzaj.
2.) Rób jak w C: zawsze zawijaj główny script w main()-o podobną funkcję(by kod był reusable)
3.) Imiona funkcji powinny odzwierciedlać zadanie funkcji. Rób je tak, jakby pisałaś psewdokod:
np. Umyc_zeby; load_file; get_name itd.
4.) Pisz sobie mini-readme zamiast błota komentarzowego w kodzie.
5.) Zrób schemat w tym readme jak kod będzie działał. Taka rozkmina-schemat.
6.) też poczytaj o dobrym loop-handling oraz przydatnych funkcjach. Nigdy nie zaszkodzi.






'''