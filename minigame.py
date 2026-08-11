import random 
secret = random.randint(1, 20) 
tries = 0
guess = 0 

print("Escolha um numero de 1 a 20")

while guess != secret:

    text = input("Tente adivinhar: ") 
    guess = int(text) 
    tries = tries + 1

    if guess < 1 or guess > 20:
        print("Fora do alcance, tente novamente.!")
    elif guess < secret:
        print("Muito baixo, tente novamente.")
    elif guess > secret:
        print("Muito alto, tente novamente.")
    else:
        print("Parabéns voçe conseguiu", tries, "tentativas.")