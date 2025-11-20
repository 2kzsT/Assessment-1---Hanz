
def determinator(num):
    if num % 2 == 0:
        return "The number is even." 
    else:
        return "The number is odd."
    # num % 2 == 0 determines if the number is even or odd
    
def main():
    user_number = int(input("Enter a number: "))
    
    result = determinator(user_number)
    print(result)
    # result asks the question (user_number) and determinator determines whether the number is odd or even

if __name__ == "__main__":
    main()