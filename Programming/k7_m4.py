# # Open, read and split a text file
# with open("login_attempts.txt", "r") as file:
#     file_text = file.read()
# print(file_text.split()) # funkcja '.split()' konwertuje TEKST na LISTE

# # metoda  '.split'  uses  STRING -> LIST
# approved_users = "elarson,bmoreno,tshah,sgilmore,eraab"
# print("before .split():", approved_users)
# approved_users = approved_users.split(",")  # argument jest separatorem, który nie zostanie wyświetlony w liście
# print("after .split():", approved_users)
# 
# print()
# # metoda '.join()'  LIST -> STRING
# approved_users = ["elarson", "bmoreno", "tshah", "sgilmore", "eraab"]
# print("before .join():", approved_users)
# approved_users = ",".join(approved_users)
# print("after .join():", approved_users)
# 
# # Uzycie .split
# with open("update_log.txt", "r") as file:  # otwarcie pliku w kontenerze 
#     updates = file.read() # przypisanie zawartości pliku (odczytu) do zmiennej 'updates'
# updates = updates.split() # przekształcenie zawartości (tekst) w LISTE
# 
# # Uzycie .join
# updates = " ".join(updates)    # przekształcenie naszej listy w TEKST ( argumentem - znakiem łączącym jest spacja )
# with open("update_log.txt", "w") as file: # otwarcie w kontenerze z parametrem 'w' (zapis/nadpis)
#     file.write(updates) # ktory pozwala nadpisywac zawartosc

""" Najważniejsze wnioski
Ważnym elementem pracy z plikami jest możliwość parsowania
zawartych w nich danych. Parsowanie oznacza konwersję danych
do formatu czytelnego. Metody .split() i .join() są przydatne do
parsowania danych. Metoda .split() umożliwia konwersję ciągu
znaków na listę, a metoda .join() umożliwia konwersję listy na ciąg znaków. """


# MOJ ALGORYTM DO SPRAWDZENIA ILOSCI NIEUDANYCH LOGOWAN PO NICKU
# CO UZYLEM DO ROZWIAZANIA TEGO
# PĘTLE 'FOR' 
# ZMIENNĄ 'COUNTER'
# INSTRUKCJA 'IF'

# Stworz funkcje ktora bedzie liczyc nieudane logowania uzytkownika
def login_check(login_list, current_user):
    counter = 0
    for i in login_list:
        if i == current_user :
            counter = counter + 1
    if counter >= 3:
        return "blocked"
    else:
        return "u can"
