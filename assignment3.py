correct_username= "nada"
correct_password="123"
user_role = "admin"
# user_role1="admin"
# user_role2="moderator"
# user_role3="user"

entered_username= input("please enter the username")
if entered_username==correct_username:
    entered_password=input("enter the password")
    if entered_password==correct_password:
        if user_role == "admin":
            print("welcome admin")
        elif user_role == "moderator":
            print("welcome moderator")
        elif user_role == "user":
            print("welcome user")
        else:
            print("unknown role")
    else:
        print("wrong password")
else:
    print("user not found")
