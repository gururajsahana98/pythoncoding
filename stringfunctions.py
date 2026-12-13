#Length of String
str1 = "Hello World"
str2 = "sahana gururaj"
print(len(str1))

#Lower
print(str1.lower())

#Upper
print(str1.upper())

#Capitalize
print(str2.capitalize())

#title
print(str1.title())


str3 = "    Hello World     "
#Strip
print(str3.strip())
print(str3.lstrip())
print(str3.rstrip())

#replace
print(str2.replace("gururaj","prashanth"))

#split
print(str2.split(" "))

#join
words = ["Gururaj", "Kalale", "Narasimha Murthy"]
print(" ".join(words))

#find
print(str2.find("g"))

#index()
print(str2.index("g"))

#count()
print(str2.count("a"))

#startswith()-- Checks if the string starts with given character/string if yes gives true else false
print(str2.startswith("sa"))

#Endswith()
print(str2.endswith("raj"))