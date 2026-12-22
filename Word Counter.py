"""Word Counter"""
print(__doc__)
while True:
    word=input("Enter any Word:")
    # checking that user has enter the word is alphabatic or numeric
    if word.isalpha():
        print(f"Length of the Word is {len(word)}")
        break
    else:
        print(f"{word} is not a Alphabetic word Enter Alphabetic word")
        continue
    

