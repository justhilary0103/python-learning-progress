print("===SIMPLE LOGIN SYSTEM===")

usrname = input("Enter a username: ")
passwd = input("Enter a password: ")

def login(usrname, passwd):
  if username == usrname and password == passwd:
    return True
  else:
    return False

print("\n===USER LOGIN PAGE===")

attempt = 1

while attempt < 4:

  username = input("Username: ")
  password = input("Password: ")

  result = login(usrname, passwd)

  if result == True:
    print("Login succesful")
    break
  else:
    print("Login failed")

  attempt += 1
    
else:
  print("Sorry! Account is locked.")
