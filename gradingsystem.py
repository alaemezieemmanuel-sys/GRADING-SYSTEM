Score = int(input("Enter your Score: "))

if Score <= 100 and Score >= 70:
    print(f'Score: {Score}')
    print("Grade : A")
    print("Remark : Excellent")

elif Score <= 69 and Score >= 60:
    print(f'Score: {Score}')
    print("Grade : B")
    print("Remark : Very Good")

elif Score <= 59 and Score >= 50:
    print(f'Score: {Score}')
    print("Grade : C")
    print("Remark :  Good")

elif Score <= 49 and Score >= 45:
    print(f'Score: {Score}')
    print("Grade : D")
    print("Remark : Pass")

elif Score <= 44 and Score >= 40:
    print(f'Score: {Score}')
    print("Grade : E")
    print("Remark : Pass")

elif Score <= 39 and Score >= 0:
    print(f'Score: {Score}')
    print("Grade : F")
    print("Remark : Fail")

else: 
    print("Enter a Valid score")