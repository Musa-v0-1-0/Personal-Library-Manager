from welcome import show_login
from home import show_home

if show_login():
    print("Welcome to your library!")
#    show_home()
else:
    print("Access Denied.")
    