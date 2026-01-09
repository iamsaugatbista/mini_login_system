from auth import signup_user, login_user

print(signup_user("saugat", "1234", "1234"))
print(login_user("saugat", "1234"))
print(login_user("saugat", "wrong"))
