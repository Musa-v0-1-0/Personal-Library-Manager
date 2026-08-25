def add_book():
    print("")
def rename_book():
    print("")
def edit_book():
    print("")
def filter_book():
    print("")
def log_out():
    print("Log out selected.")
    return True
def quit_app():
    print("Quit selcted.")
    return False
    

def show_home():
    print("""=============
          ===WELCOME===
          =============""")
          
    print("""What would you like to do.
          1.Add Book
          2.Rename Book
          3.Edit Book
          4.Filter
          5.Log Out
          6.Quit
          """)
          
    choice = input("Input a number for your choice: ")
    #A different way of approaching multiple options than shown in "welcome.py"
    if choice in choices:
        return choices[choice]()
    else:
        print("Invalid input.")
    
    
choices = {
        "1":add_book,
        "2":rename_book,
        "3":edit_book,
        "4":filter_book,
        "5":log_out,
        "6":quit_app
        }
    
