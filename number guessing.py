import random


def number_guessing_game():
  # Computer 1 se 100 ke darmiyan aik random number sochega
  secret_number = random.randint(1, 100)
  attempts = 0

  print("Number Guessing Game mein Khush Amdeed!")
  print("Main ne 1 se 100 ke darmiyan aik number socha hai. Guess karein!")

  # Jab tak sahi number guess nahi hota, loop chalta rahega
  while True:
    guess = int(input("\nApna guess likhein: "))
    attempts += 1

    if guess < secret_number:
      print("Bohat chota number hai! Thora bara number sochein.")
    elif guess > secret_number:
      print("Bohat bara number hai! Thora chota number sochein.")
    else:
      print(
          f"Mubarak ho! Aap ne {attempts} koshishon mein sahi number"
          f" ({secret_number}) dhoond liya!"
      )
      break  # Sahi jawab milne par loop khatam


# Game shuru karne ke liye function call karein
number_guessing_game()
