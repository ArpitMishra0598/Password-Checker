import string
import re
password = input("Enter The Password: ")

def has_seq(password):

    for i in range(0, 8):
        seq=f"{i}{i+1}{i+2}"
        seq1=f"{i+2}{i+1}{i}"
        if seq in password or seq1 in password:
            return True
    return False
    
def has_repetition(password):
    return bool(re.search(r'(.)\1{2,}', password))

    
upper_case = any([1 if c in string.ascii_uppercase else 0 for c in password])
lower_case = any([1 if c in string.ascii_lowercase else 0 for c in password])
special = any([1 if c in string.punctuation else 0 for c in password])
digits = any([1 if c in string.digits else 0 for c in password])

length = len(password)
score = 0
characters = [upper_case, lower_case, special, digits]

with open('common.txt', 'r') as f:
    common = f.read().splitlines()

if password in common:
    print("Password is a common password, Score = 0/10")
    exit()

if has_seq(password):
    print("The Password Has Sequence, Not optimal password")
    exit()

if has_repetition(password):
    print("The password has same digit repetition, Not optimal password")
    exit()



if length > 8:
    score+=1
        
if length > 12:
    score+=1

if length >=15:
    score+=1

if length >=20:
    score+=1

print(f"The Length of The Password is {length}!!, adding {score} points")

if sum(characters) > 1:
    score+=1

if sum(characters) > 2:
    score+=1

if sum(characters) > 3:
    score+=1

if sum(characters) > 4:
    score+=1

print(f"The Number of Character types used is {sum(characters)}!!, {score} points so far")


if score < 4:
    print(f"The password is weak, needs improvement, score: {score}/8")
elif score == 4 :
    print(f"Password is good enough, but can be better, score:{score}/8")
elif score > 4 and score <= 6:
    print(f"password is great!!, score:{score}/8")
elif score > 6:
    print(f"password is strong, good choice, score:{score}/8")
        


            

        