
name = input("What is your name?: ")
hometown = input("Where are you from?: ")
age = int(input("What is your age?: "))
# input asks the questions

info = {
    "name": name,
    "hometown": hometown,
    "age": age
}
# dictionary is used to store variables to later use in the print

print(
    "Name: " + info["name"],
    "Hometown: " + info["hometown"],
    "Age: " + str(info["age"])
)

# str can help with integers
