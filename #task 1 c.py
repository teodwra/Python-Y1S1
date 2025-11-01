#task 1 c
"""
This code takes a user input of a sequence of integers without spaces and then checks if the input contains only numbers,
if it doesn't the user is asked to enter a valid sequence of numbers, if a valid sequence has been entered the program
calculates the sum of all of the individual numbers entered in the sequence and then prints the result
"""
totalnum = 0 #initialize variable to store total sum of numbers
while True: #start loop to get valid sequence from user
    sequence = input("Enter a series of numbers with no spaces")
    if all(num.isdigit() for num in sequence):
        break #if condition is met exit from the loop
    else:
        print("Please enter a valid sequence of integers") #if condition is not met this lets the user know to enter a valid input

for i in range(0,len(sequence)): #loops through each character in sequence and converts it to an integer, then adds it to the total sum
    totalnum = totalnum +int(sequence)     
total = sum(int(digit) for digit in sequence) #sum of numbers
print(f"The sum of the digits in {sequence} is {total}") #f string to print the sequence given by the user and the total sum calculated
