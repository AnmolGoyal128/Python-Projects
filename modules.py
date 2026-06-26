val = str(input("may i tell you a joke?  YES/NO: "))


if "YES" in val:
    print("Printing Jokes.......")
import pyjokes
#print("Printing Jokes.......")
#this prints a random jokes


joke = pyjokes.get_joke()
print(joke)

import pyttsx3

engine = pyttsx3.init()
engine.say(joke)
engine.runAndWait()
