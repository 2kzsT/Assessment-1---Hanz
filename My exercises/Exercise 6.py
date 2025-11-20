
wordpass = "12345"
blaziken = 5
dratini = 0

while dratini < blaziken:
    marshadow = input ("What is the password? ") 

    if marshadow == wordpass:
        print ("Password correct.")
        break
    # marshadow holds the input for asking the password if "wordpass" is used then it displays the correct password

    else:
        dratini += 1
        remaining_attempts = blaziken - dratini

        if remaining_attempts > 0:
            print(f"The password is wrong. You have {remaining_attempts} attempt(s) left. ")
        else:
            print("You've reached the maximum attempts. ")

            # if wordpass isnt used, then remaining_attempts will display the amount of attempts before getting the question wrong