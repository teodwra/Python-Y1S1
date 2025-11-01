# task 1 b
"""
The code below is a defined function which takes a string input from the user to get their name, then asks for their weight and height. The weight is checked to ensure it is a valid positive integer. 
The height is taken in centimetres and converted to metres. The function then calculates the BMI using the formula: BMI = weight / (height in meters squared). 
The BMI is categorized as underweight, healthy, overweight, or obese based on the calculated value. 
The program then prints the user's details, including the BMI and its category, and appends this information to a CSV file named 'BMI.csv'. 
The function then opens the file in the default editor using code and clears the terminal screen.
"""




import os

def main():
    
    while True:
        name = input("What is your name? ") #ask user to enter their name
        if name.isalpha(): #if user input contains only alphabetic characters, input is valid
            break #break out of the loop
        else: #if not then:
            print("Please enter a string") #lets user know to enter a valid input to be accepted

    
    while True: 
        try:
            weight = int(input("What is your weight in kilograms? ")) #ask user to enter their weight
            if weight > 0: #if weight given by the user is greater than 0, input is valid
                break #break out of the loop
            else: #if not then:
                print("Please enter a number greater than 0") #lets user know to enter a valid input to be accepted
        except ValueError: #exception when argument of correct data type received but invalid value
            print("Please enter a valid integer") #lets user know to enter a valid input to be accepted
    
    while True:
        try:
            height = int(input("What is your height in centimetres? ")) #ask for user's height in cm
            if height > 0:
                break
            else:
                print("Please enter a number greater than 0")
        except ValueError:
            print("Please enter a valid integer")
    
    height_to_meters = height / 100 #convert height to meters
    bmi_metrics = weight / (height_to_meters ** 2) #calculate BMI using formula: BMI = weight / height in meters^2

    #set category of each BMI range
    if bmi_metrics < 18.5:
        category = "underweight"
    elif bmi_metrics >= 18.5 and bmi_metrics < 25:
        category = "healthy"
    elif bmi_metrics >= 25.0 and bmi_metrics < 30:
        category = "overweight"
    else:
        category = "obese"

    #content variable containing all of the user's details
    content = f"Name: {name} \n Height: {height} cm \n Weight: {weight} kg \n Total BMI: {bmi_metrics:.2f} \n Category: {category}"
    print(content) #print content

    filename = "BMI.csv" #set the name of the file to BMI.csv
    with open(filename, "a") as file: #open the file & ("a" = append)
        file.write(content) #write the contents of the user's details to the file
        file.write("\n") #write each entry on a new line

    os.system(f"code {filename}") #open csv file in IDE

main() #call function to execute program
