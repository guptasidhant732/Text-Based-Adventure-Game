import random

def play_game():
    health = 100
    score = 0

    print("================================")
    print("     TEXT BASED ADVENTURE GAME")
    print("================================")
    print("You are in a mysterious forest!")

    while health > 0:
        print("\nChoose your option:")
        print("1. Enter the Cave")
        print("2. Cross the River")
        print("3. Quit Game")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            print("\nYou entered a dark cave!")
            damage = random.randint(10, 40)
            health -= damage

            print("A monster attacked you!")
            print("You lost", damage, "health.")

            if health > 0:
                score += 20
                print("You survived the attack!")
                print("You earned 20 points.")

        elif choice == "2":
            print("\nYou crossed the river!")
            print("You found a hidden treasure!")
            score += 50
            print("You earned 50 points.")

        elif choice == "3":
            print("\nThanks for playing!")
            break

        else:
            print("Invalid choice! Please try again.")

        print("\nHealth:", health)
        print("Score:", score)

    if health <= 0:
        print("\nGAME OVER!")
        print("Your health reached zero.")

    print("\nFinal Score:", score)


play_game()
