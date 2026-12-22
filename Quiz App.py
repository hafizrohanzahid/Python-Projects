"""Simple Quiz App"""
print(__doc__)

Quiz = {
    "What is the capital city of Pakistan": {
        "options": ["Lahore", "Islamabad", "Karachi", "Peshawar"],
        "answer": "Islamabad"
    },

    "Which planet is known as the Red Planet": {
        "options": ["Earth", "Jupiter", "Mars", "Venus"],
        "answer": "Mars"
    },

    "What is the largest continent in the world": {
        "options": ["Africa", "Europe", "Asia", "Australia"],
        "answer": "Asia"
    },

    "How many continents are there in the world": {
        "options": ["5", "6", "7", "8"],
        "answer": "7"
    },

    "Which language is mainly used for web page structure": {
        "options": ["Python", "HTML", "C++", "Java"],
        "answer": "HTML"
    },

    "Which data type is used to store True or False in Python": {
        "options": ["String", "Integer", "Boolean", "Float"],
        "answer": "Boolean"
    },

    "Which symbol is used for comments in Python": {
        "options": ["//", "#", "/*", "$"],
        "answer": "#"
    },

    "What is the output of 10 % 3 in Python": {
        "options": ["0", "1", "2", "3"],
        "answer": "1"
    },

    "Which keyword is used to define a function in Python": {
        "options": ["function", "define", "def", "fun"],
        "answer": "def"
    },

    "Which collection stores data in key-value pairs in Python": {
        "options": ["List", "Tuple", "Set", "Dictionary"],
        "answer": "Dictionary"
    }
}
score=0
result=[]

# Go through each question and its data
for question, data in Quiz.items():
    # Display the current question
    print("\n" + question)

    # Display all four options with numbers
    for number, option in enumerate(data["options"], start=1):
        print(f"{number}. {option}")

    # Ask the user to select an option
    choice = int(input("Enter your choice (1-4): "))

    # Get the actual answer selected by the user
    selected_answer = data["options"][choice - 1]

    # Check if the selected answer is correct
    if selected_answer == data["answer"]:
        score += 1
        result.append("Correct Answer ✅")
    else:
        result.append("Wrong Answer ❌")


# Display the results heading
print("\n===== Quiz Results =====")

# Display the result of each question
for number, result in enumerate(result, start=1):
    print(f"Question {number}: {result}")

# Display the final score
print(f"\nYour Score: {score}/{len(Quiz)}")

