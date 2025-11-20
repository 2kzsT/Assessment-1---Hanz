
# 1st loop: Write a loop that counts up from 0 to 50 in increments of 1.
print("1st loop (0 to 50)")
for num in range (51):
    print(num, end=" ")
print ("\n")
# 51 is used for the limit

#2nd loop: Write a loop that counts down from 50 to 0 in decrements of 1.
print("2nd loop (50 to 0)")
for num in range (50, -1, -1):
    print(num, end=" ")
print ("\n")
# 50, -1, -1 allows it to use decrements, going down

# 3rd loop: Write a loop that counts up from 30 to 50 in increments of 1.
print("3rd loop (30 to 50)")
for num in range (30, 51):
    print(num, end=" ")
print ("\n")
# 30 bring the starting point, 51 being the endgoal

# 4th loop: Write a loop that counts down from 50 to 10 in decrements of 2.
print("4th loop (50 to 10 (decrements of 2))")
for num in range (50, 9, -2):
    print(num, end=" ")
print ("\n")
# 50, 9, -2, the stopping point is 9 and -2 allows it to count down in 2 digits

# 5th loop: Write a loop that counts up from 100 to 200 in increments of 5.
print("5th loop (100 to 200 (increments of 5))")
for num in range (100, 201, 5):
    print(num, end=" ")
print ("\n")
# 100, 201, 5, the stopping point is 201, 5 allows it to count by 5 digits