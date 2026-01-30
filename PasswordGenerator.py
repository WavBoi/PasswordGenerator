import string
import random

print ("Welcome to Password Generator")

letters = list(string.ascii_letters)
numbers = list(string.digits)
symbols = list(string.punctuation)

nr_letters = int(input("How many letters would you like to generate? "))
nr_numbers = int(input("How many numbers would you like to generate? "))
nr_symbols = int(input("How many symbols would you like to generate? "))

password =[]
for i in range(nr_letters):
    password.append(random.choice(letters))
for i in range(nr_numbers):
    password.append(random.choice(numbers))
for i in range(nr_symbols):
    password.append(random.choice(symbols))

random.shuffle(password)
fipass = "".join(password)

print(fipass)

