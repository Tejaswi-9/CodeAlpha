import random
HGM=["apple","pineapple","chair","robot","house","banana","jam","comopany","crazy","jump","play","hangman","play","game"]

word=random.choice(HGM)

guess_ltr=[]
wrong_atp=0
max_atmp=6

show=["_"]*len(word)
print("Word: \t")
while wrong_atp<max_atmp and "_" in show:
    print(" ".join(show))
    guess=input("Enter a letter: ").lower()

    if guess in guess_ltr:
        print("Altered guessed!")
        continue

    guess_ltr.append(guess)

    if guess in word:
        for i in range(len(word)):
            if word[i]==guess:
                show[i]=guess

    else:
        wrong_atp+=1
        print("Wrong guess!")
print("\nFinal Word: ",word)

if "_" not in show:
    print("---You won!---")
else:
    print("You lost the game!")