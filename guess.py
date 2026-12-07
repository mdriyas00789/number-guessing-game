import random
secret=random.randint(1, 10)
attempts =0
while True:

    guess=int(input("guess the number from 1 to 10:"))
    attempts=attempts+1
    if guess>secret:
        print("Too hightry again")
    elif guess<secret:
        print('Too Low well tried')
    else:
        print("Correct Answer and ur attempts is:",attempts)
        break
    
