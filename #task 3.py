#task 3
#open file

#task 3
"""
The code below is a set of functions that perform certain operations and searches on the text file: 'machine-stops.txt'
The first part of the code asks the user to input a filename, making sure the correct file is inputted
The function "countToken(filename)" asks the user for a specific word and counts how many times that word appears in the file, displaying the result
The input word is case-insensitive and spaces around the word are stripped
The function "countTokens()" calculates the total number of words in the text file, counting the words by splitting the content by spaces
The function "normalisedFrequency(token)" calculates the normalized frequency of a specific token (word) in the text file, which divides the count of the token by the total word count in the file
The token's frequency is displayed with six decimal places
The function "sentenceCount()" counts the number of sentences in the text file, sentences ending with a period ('.'), question mark ('?'), or exclamation mark ('!')
The function "sentencesContaining(filename, particulartoken)" finds all of the sentences in the text file that contain a specific word (token) and returns them as a list. The search is case-insensitive
The program continues to ask the user for valid string inputs when asking for the word to count or search.
It also handles invalid inputs by requesting the user to try again until a valid string is entered
"""



import os
os.system('cls')
filename = input("Please enter a filename") #ask user to enter a filename
while filename != "machine-stops.txt": #if user's input is not "machine-stops.txt"
    print("Please try another entry") #asks user to enter another entry/filename
    filename = input("Please enter a filename")
file = open(filename, "r") #once the valid entry has been entered, file is opened

    

def countToken(filename): #function to count how many times a specific word occurs in the text file
    while True:
        specificinp = input("What word would you like to count for?").strip().lower() #ask user what word they would like to count for
        if specificinp.isalpha(): #if the input contains only alphabetical characters
            break #break out of the loop
        else: #if not:
            print("Please enter a string") #asks user to enter valid input

    with open(filename, 'r') as file: #opens file & ("r" = read)

        userinpwordcount = 0 #initializes word count
        content = file.read() #open file and read contents of file
        userinpwordcount = content.lower().split().count(specificinp) #count occurrences of specific word (case-insensitive)
        print(f"Word counted for: {specificinp}, {userinpwordcount}") #output word count

countToken('machine-stops.txt') #call function with filename "machine-stops.txt"




def countTokens(): #function to count total number of words in text file
    wordcount = 0 #initialize wordcount variable
    with open(r'machine-stops.txt', 'r') as file: #open file and read its contents
        content = file.read()
        rows = content.split() #split content into words separated by spaces and count number of words
        wordcount += len(rows) 
        print("Number of words in text file: ",wordcount) #output wordcount
countTokens() #call function



def normalisedFrequency(token): #function to calculate frequency of given word in file
    tokencount = 0 #initialize tokencount
    wordcount = 0 #initialize wordcount

    token = token.lower() #convert token to lowercase making sure it is case-insensitive

    with open(r'machine-stops.txt', 'r') as file: #open file and read file contents
        content = file.read()
        rows = content.split() #split content into words and convert them to lowercase
        rows = [word.lower() for word in rows]

        wordcount += len(rows) #count total number of words in file
        tokencount = rows.count(token.lower()) #count how many times specific word/token appears

        if wordcount > 0: #if wordcount is greater than 0
            tokenfrequency = tokencount / wordcount #calculate frequency by using this formula
            print(f"{tokenfrequency:.6f}") #print frequency and round to 6 figures
        else: #if word count is 0 or less than 0
            print("Empty file") #output empty file

while True:
    token_input = input("What word would you like to search the frequency for?").strip() #ask user what word they would like to search the frequency for
    if token_input.isalpha(): #check if word contains only alphabetical characters
        normalisedFrequency(token_input) #call function
        break #exit loop
    else:
        print("Please enter a string") #if condition is not met user is asked to enter another input

    


                
def sentenceCount(): #function to count how many sentences are in the text file
        sentenceCount = 0 #initializes count by setting it to 0
        with open(r'machine-stops.txt', 'r') as file: #opens file and reads contents
            content = file.read()
            punctuation = ['.', '?', '!'] #list of sentence-ending punctuation
            for char in content:
                if char in punctuation:
                    sentenceCount += 1 #increment sentence count for each sentence-ending punctuation mark
            print("Number of sentences in text file: ", sentenceCount) #output sentence count


sentenceCount() #call function



def sentencesContaining(filename, particulartoken): #function to find all sentences containing specific word, parameters taken: filename and particulartoken
    with open(filename, 'r') as file: #opens file and reads contents
        content = file.read()

        particulartoken = particulartoken.lower() #convert token to lowercase making sure it is case-insensitive
        content = content.lower() #convert content to lowercase

        punctuation = ['.', '?', '!'] #list of sentence-ending punctuation
        sentence = ""
        total = [] #list to store sentences containing specific token

        for char in content: #iterate over each character in content to find sentences
            sentence += char
            
            if char in punctuation: #if sentence-ending punctuation is found 
                if particulartoken in sentence: #check if sentence contains token
                    total.append(sentence.strip()) #remove extra whitespace
                sentence = ""  #reset sentence after each punctuation mark
        return total #return list of sentences containing token
                
while True:
    particulartoken = input("What word would you like to search sentences for?").strip() #ask user for word to search in sentences
    if particulartoken.isalpha(): 
        break
    else:
        print("Please enter a string")
                
result = sentencesContaining('machine-stops.txt', particulartoken) #call function and print sentences containing the token

for sentence in result:
    print(f"{sentence} \n") #print sentences on a new line for each of them
                
