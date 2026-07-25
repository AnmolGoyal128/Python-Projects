import random

top_of_range = input("Type a number: ")

if top_of_range.isdigit():
    top_of_range = int(top_of_range)
    
    if top_of_range <= 0:
        print("Please type a number larger than 0 next time.")
        quit()
else:
    print("Please type a number next time.")
    quit()

# This loop will keep the game running until you decide to stop it
while True:
    random_number = random.randrange(0, top_of_range)
    print(random_number)
    
    # Optional: Add a way to break the loop so it doesn't run forever
    # user_input = input("Press Enter to get another number or 'q' to quit: ")
    # if user_input == 'q':
    #     break