"""
The code below takes an input from the user for a number of light years as a float format/datatype and accepts it if the input is greater than 0, if it is not it asks the user to re-enter
an input which is greater than 0 in a while loop, if the user's input is greater than 0 the input is accepted and the program calculates the value of kilometers by dividing the user's input
by the set value which light years is defined. The program then asks the user if they would like to repeat the process with a given choice of yes or no, if the user's input is "yes" then 
the program will start again from the beginning and the loop will repeat until the condition is met, asking the user to enter an input of light years, if the user's input is no the program 
will terminate.
"""


import os
os.system('cls') #clears terminal window

km_to_ly = 0.00000000000010570 #constant variable that holds value of conversion from km to ly

while True:  #while loop that continues until condition is met
    try: 
        lightyears = float(input("Enter a value of light years: ")) #takes a user input of float datatype
        if lightyears > 0: #checks if value is greater than 0
            kilometers = lightyears / km_to_ly #converts input light years to kilometers
            print("Lightyears to Kilometers:", kilometers) #prints out converted input
            repeat = input("Would you like to perform the operation again (yes/no): ") #asks user if they would like to perform another conversion
            if repeat.lower() != "yes": #if user inputs anything other than yes the loop will break, otherwise it will loop again
                break
        else:
            print("Please enter a number greater than 0") #if user input is 0 or less than 0, it will ask for another input greater than 0
    except ValueError:
        print("Please enter a valid number") #if it is not a valid number it will catch the error
