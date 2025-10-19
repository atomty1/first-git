
score = int(input("Enter your score: "))
if(70 <= score and score <= 100):
    print("Excellent")
elif(60 <= score <= 69):
        print("Good")
elif(50 <= score <= 59):
        print("Average")
elif(45 <= score <= 49):
        print("Fair")
elif(40 <= score <= 44):
        print("Poor")
elif(0 <= score <= 39):
        print("Fail")
else:
    print("Out of range")