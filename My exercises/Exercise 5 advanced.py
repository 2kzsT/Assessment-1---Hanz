
month_days = {
   1: 31, #January
   2: 28, #February
   3: 31, #March
   4: 30, #April
   5: 31, #May
   6: 30, #June
   7: 31, #July
   8: 31, #August
   9: 30, #september
   10: 31, #October
   11: 30, #November
   12: 31 #December
}
# dictionary to store all the values

while True: 
    moth= int(input("Month number:"))

    if 1 <= moth <= 12:
        if moth == 2:
            leap = input("Is this a leap year? (Yes/No):").lower()
            # variable == 2 allows february to be asked if it is a leap year or not

            if leap == "yes":
                print("There are 29 days in February during leap year.")
            else:
                print("There are 28 days in February.")
                # if "yes" is typed then it displays 29 days, 28 if not
        else:
            print(f"There are {month_days[moth]} days in month {moth}")
            break
    else:
        print("Please put a number between 1-12")    

