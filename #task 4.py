#task 4
""""
The code below is a defined function which simulates the Monty Hall problem. The function "monty_hall(entries, switch=False)" takes in two parameters: the number of simulations to run "(entries)" and whether
the contestant will switch doors after Monty reveals a non-car door "(switch)". The function simulates the Monty Hall problem for a given number of entries. For each simulation, three doors are set up, 
one with a car (represented by "1") and two with goats (represented by "0"). A random door is chosen by the contestant, and then Monty opens a door with a goat behind it. If the "switch" parameter is "True",
the contestant switches to the other remaining door. The function then checks if the contestant's final choice is the car, and counts how many times this happens. Finally, it calculates the win percentage 
by dividing the number of wins by the total number of simulations and returns this percentage. The program asks the user to input the number of simulations and runs the simulation with the default 
behavior (no switching). The win percentage is then printed. The greater the number the closer it will be to 33%.
"""

import random
import os

os.system('cls')

def monty_hall(entries, switch=False): #define function for Monty Hall problem, parameters: entries and switch=False
    car_count = 0 #initialize count of wins

    for _ in range(entries): #loop over games played
        doors = [0, 0, 0] #initialize list of three doors 0 = goat and 1 = car
        car = random.randint(0, 2) #randomly select door
        doors[car] = 1 #set car behind chosen door

        contestant_choice = random.randint(0, 2) #randomly pick a door for the contestant

        monty_choice = None #monty opens a door that is a goat
        for i in range(3):
            if i != contestant_choice and doors[i] != 1:
                monty_choice = i
                break #monty reveals goat and breaks out of loop

        if switch: #if switch = true choose remaining door
            contestant_choice = next(i for i in range(3) if i != contestant_choice and i != monty_choice)

        if doors[contestant_choice] == 1:
            car_count += 1 #if contestant wins, increment the win count
    print(f"Total wins: {car_count}")

    win_percentage = (car_count / entries) * 100 #calculate win percentage with the following formula
    return win_percentage #return win percentage

while True:
    try:
        entries = int(input("How many times would you like to play? ")) #asks user how many times they would like to play the game
        if entries > 0: #if user input is greater than 0
            break #exit the loop
        else: #if not:
            print("Please enter a number greater than 0") #lets user know to enter a valid input
    except ValueError:
        print("Please enter a valid integer") #lets user know to enter a valid input that will be accepted

switch = False #set switch parameter to false meaning contestant will not switch doors

win_percentage = monty_hall(entries, switch) #call function

print(f"Total games played: {entries}")
print(f"Win percentage: {win_percentage:.2f}%") #print percentage and round to 2 decimal places
