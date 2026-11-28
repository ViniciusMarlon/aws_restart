# Trabalhar com o tipo de dados String
myString = "This is a string."
print(myString)
print(type(myString))
print(myString + " is of the dados type " + str(type(myString)))

# Concatenação
firstString = "water"
secondString = "fall"
thirdString = firstString + secondString
print(thirdString)

# Entrada de usuário
name = input("What is your name? ")
print(name)

# Formatação
color = input("What is your favorite color?  ")
animal = input("What is your favorite animal?  ")
print("{}, you like a {} {}!".format(name, color, animal))