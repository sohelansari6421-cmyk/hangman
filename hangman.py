import random

print("welcome to hangman")
word = ["welcome", "hello world", "guesses", "hangman", "incorrect"]
secret_word = random.choice(word)


first_word = secret_word[0]

last_word = secret_word[-1]
print(f"HINT: The word has {first_word} characters and starts with '{last_word}'")


print("U  are only gone six guesses")
limit = 6
game_over = False

while not game_over:
    print(f"\nRemaining attempts: {limit}")
    guess = input("Gusese a word: ").lower()
    if guess == secret_word:
        print("you won the game")
        game_over = True

    else:
        limit -= 1
        print("incorrect ")

        if limit == 0:
            print(f"you loose the game \nsecret word {secret_word}")

            game_over = True
