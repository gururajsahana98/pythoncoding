import random

letters = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
numbers= ['0','1','2','3','4','5','6','7','8','9']
symbols= ['!','@','#','$','%','^','&','*']

print("Welcome to the password generator!")
nr_letters = int(input("How many letters would you like in your password?\n "))
nr_symbols = int(input("How many symbols would you like in your password?\n "))
nr_numbers = int(input("How many numbers would you like in your password?\n"))

password = []

new_password = ""

for i in range(1,nr_letters+1):
    password.append(random.choice(letters))

for j in range(1,nr_symbols+1):
    password.append(random.choice(symbols))

for k in range(1,nr_numbers+1):
    password.append(random.choice(numbers))

print(password)

random.shuffle(password)

for i in password:
    new_password += i



print(new_password)