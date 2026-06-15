import random

words = ["Apple","Orange","Banana","Grape","Flower","Chair","Television",
         "Bike","Car","Bus","Chopstick","Study","Eat","Write","Read",
         "Sing","Talk","Dragon","Slime","Football","Cricket",
         "Voleyball","Basketball"]

ran = random.choice(words)

attempt = len(ran)
completed = ""

for i in range(len(ran)):
    print("_", end=" ")
print()

while attempt > 0:
    guess = input("\nEnter letter: ").capitalize()

    if guess in ran:
        print("Correct")
        completed = completed + guess

        won = True

        for letter in ran:
            if letter in completed:
                print(letter, end=" ")
            else:
                print("_", end=" ")
                won = False

        print()

        if won:
            print("You Won!")
            break

    else:
        print("Not Correct")
        attempt -= 1
        print("Attempts Left:", attempt)

if attempt == 0:
    print("You Lost!")
    print("The word was:", ran)
