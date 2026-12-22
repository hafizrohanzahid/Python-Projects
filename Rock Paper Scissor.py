"""Rock Paper Scissor"""
print(__doc__)
images={
    1: "👊",
    2: "📄",
    3: "✂️"
}
while True:
    num1=int(input("Enter a number (1-3) by player 1:"))
    num2=int(input("Enter a number (1-3) by player 2:"))
    if num1==1 and num2==3 or num1==2 and num2==1 or num1==3 and num2==2:
        if num1==1:
            images[1]
        elif num1==2:
            images[2]
        elif num1==3:
            images[3]
        print(f"Player 1 selected {images[num1]}")
        if num2==1:
            images[1]
        elif num2==2:
            images[2]
        elif num2==3:
            images[3]
        print(f"Player 2 selected {images[num2]}")
        print("Player 1 Won")
        break
    elif num2==1 and num1==3 or num2==2 and num1==1 or num2==3 and num1==2:
        if num1==1:
            images[1]
        elif num1==2:
            images[2]
        elif num1==3:
            images[3]
        print(f"Player 1 selected {images[num1]}")
        if num2==1:
            images[1]
        elif num2==2:
            images[2]
        elif num2==3:
            images[3]
        print(f"Player 2 selected {images[num2]}")
        print("Player 2 Won")
        break     
    elif num1==1 and num2==1 or num1==2 and num2==2 or num1==3 and num2==3:
        if num1==1:
            images[1]
        elif num1==2:
            images[2]
        elif num1==3:
            images[3]
        print(f"Player 1 selected {images[num1]}")
        if num2==1:
            images[1]
        elif num2==2:
            images[2]
        elif num2==3:
            images[3]
        print(f"Player 2 selected {images[num2]}")
        print("Game is draw")
        continue
    else:
        print("Choose number between (1-3)") 
        continue       
