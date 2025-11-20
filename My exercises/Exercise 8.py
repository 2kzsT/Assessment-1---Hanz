
# ("Jake" "Zac", "Ian", "Ron", "Sam", "Dave") "Sam".

firefly = [
    "Jake".lower(),
    "Zac".lower(),
    "Ian".lower(),
    "Ron".lower(),
    "Sam".lower(),
    "Dave".lower()
]
# firefly is used to store all the variables, .lower() is used incase the first word isn't capitalized

leap = input("Are you looking for Sam? (yes/no)").lower()

if leap == "yes":
    print("Searching...")
    mangnifying_glass = "Sam".lower()
else:
    mangnifying_glass = input("Who are you looking for?").lower()
    # if "yes" is put, sam is selected in the list immediately, else it asks who the user is looking for
    
if mangnifying_glass in [name.lower() for name in firefly]:
    print(f"{mangnifying_glass.capitalize()} is in the list.")
else:
    print(f"{mangnifying_glass.capitalize()} is not on the list.")
    # magnifying_glass is the second question or input, .capitalize() and .lower() is used for capitalization