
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

while True: 
    moth= int(input("Month number:"))

    if 1 <= moth <= 12:
        print(f"There are {month_days[moth]} days in month {moth}")
        break
    else:
        print("Put a number between 1-12.")