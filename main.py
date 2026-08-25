from welcome import show_login
from home import show_home

running = True
while running:
    if show_login():
        print("Welcome to your library!")
        if show_home():
            continue
        else:
            print("""Closing app...
                  App closed.""")
            running = False
    else:
        print("Access Denied.")

