import random



def generateRandomNumber():
    return random.randrange(0, 20)

def userInput():
    userNum = int(input("Enter a random number: "))
    return userNum

def checkNumber(compNum, userNum):
    if (userNum == compNum):
        print("Guessed correctly!")
        return 'correct'
    elif (userNum > compNum):
        print("You guessed too high")
        return 'too high'
    elif (userNum < compNum):
        print("You guessed too low")
        return 'too low'
    

def outputResult(outcome):
    if (outcome == 'correct'):
        pass
    elif (outcome == 'high'):
        print("Choose a lower number")
    elif (outcome == 'low'):
        print("Choose a higher number")
    

def main():
    compNum = generateRandomNumber()
    outcome = None

    while outcome != 'correct':
        userNum = userInput()
        outcome = checkNumber(compNum, userNum)
        outputResult(outcome)

if (__name__ == "__main__"):

    main()
