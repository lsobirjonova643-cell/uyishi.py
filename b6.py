
talabalar = [("Ali", 85), ("Vali", 70), ("Salim", 75), ("Aziz", 98)]

jami_ball = 0
eng_yuqori_ism = ""
eng_yuqori_ball = -1

print("Talabalar va ularning ballari:")

for ism, ball in talabalar:
    print(f"{ism}: {ball}")
    
    
    jami_ball += ball
    
    
    if ball > eng_yuqori_ball:
        eng_yuqori_ball = ball
        eng_yuqori_ism = ism


ortacha_ball = jami_ball / len(talabalar)


print("\nEng yuqori ball egasi:", eng_yuqori_ism, f"({eng_yuqori_ball} ball)")
print("O'rtacha ball:", ortacha_ball)
