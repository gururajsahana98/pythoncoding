print("Welcome to Python Pizza Deliveries!")
size =input('What size pizza do you want? S, M or L: ')
pepparoni=input("Do you want pepparoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")

bill=0
if size == "S":
    bill+=15
elif size == "M":
    bill+=20
elif size == "L":
    bill+=25
else:
    print("Please enter a valid size")

if pepparoni == "Y":
    if size == "S":
        bill+=2
    else:
        bill+=3

if extra_cheese == "Y":
    bill+=1

print(f"Your final bill is: ${bill}.")



