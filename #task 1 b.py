#task 1 b
"""
The code below is a defined function which takes a string input from the user in a string variable and is passed inside of the function's parameters, the substring variable is defined with the
value of the string ".ac.uk". The if statement checks if the user's input's last 6 characters end with ".ac.uk", if so the program returns true, otherwise it returns false.
"""

def check_ac_uk(string): #function which takes in the argument "string"
    """
    Checks if the given string ends with '.ac.uk'.
    
    >>> check_ac_uk("mango.yellow.gr")
    False

    >>> check_ac_uk("teodora.condurache24@my.northampton.ac.uk")
    True

    >>> check_ac_uk("helloworld!")
    False

    >>> check_ac_uk("leopard.ac.uk")
    True
    """
    substring = ".ac.uk" #substring to check for at the end of the user input string
    if string[-6:] == substring:  #checks last 6 characters of user's input to see if they match the constant variable substring
        return True #if yes return true
    else:
        return False #if no return false

if __name__ == "__main__":
    import doctest #import for validating substrings
    doctest.testmod(verbose=True) #checks if docstring inputs match substring
    

    string = input("Enter an input: ") #ask for user input
    content = check_ac_uk(string) #call function with user's input and store result in content variable
    print(content)  #outputs if input ends with .ac.uk

