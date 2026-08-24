def show_login():
    print("""============
          ===PERSONAL LIBRARY MANAGER===
          ============""")
          
    print("""What would you like to do.
          1.Create New User
          2.Log In
          3.Quit
          """)
          
    choice = input("Input a number for your choice: ")
    
    if choice == "1":
        new_user()
    elif choice == "2":
        return log_in()
    elif choice == "3":
        quit_app()
    else:
        print("Invalid option.")

          
          
          
          
          
def new_user():
    print("")
    

def log_in():
    print("Log in selected.")
    
    username = input("input username: ")
    password = input("input password: ")
    
    if username == "test" and password == "1234":
        print("Login successful!")
        return True
    else:
        print("Invalid username or password.")
        return False

def quit_app():
    print("")
    
    
