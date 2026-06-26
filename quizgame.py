print("Welcome to my computer Quiz!")

playing = input("Do you want to play? ")
# print(playing)
# .lower() converts averything to lower case letter
# .upper() converts everything to upper case letter
if playing.lower() != "yes":
    quit()
print("Okay! let's play :)")

score = 0

answer = input("What does CPU stand for? ").lower()
if answer == "central processing unit":
    print("Correct!")
    score = score +1
else:
    print("Incorrect")
answer = input("what does GPU stands for? ").lower()
if answer == "graphics processing unit":
    print("Correct!")
    score += 1
else:
    print("Incorrect")
answer = input("What does RAM stand for? ").lower()
if answer == "Random access memory":
    print("Correct!")
    score += 1
else:
    print("Incorrect")
answer = input("What does PSU stand for? ").lower()
if answer == "power supply unit":
    print("Correct!")
    score += 1
else:
    print("Incorrect")

print("You got " + str(score) + "question correct!")
print("You got " + str((score/4)*100) + "%.")