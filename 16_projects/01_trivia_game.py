import random

questions = {
    "What is the keyword to define a function in Python?": "def",
    "Which data type is used to store True or False values?": "boolean",
    "What is the correct file extension for Python files?": ".py",
    "Which symbol is used to comment in Python?": "#",
    "What function is used to get input from the user?": "input",
    "How do you start a for loop in Python?": "for",
    "What is the output of 2 ** 3 in Python?": "8",
    "What keyword is used to import a module in Python?": "import",
    "What does the len() function return?": "length",
    "What is the result of 10 // 3 in Python?": "3"
}

# Randomly ask 5 questions
def python_trivia_game():
    keys = list(questions.keys())
    total_questions = 5
    score = 0
    
    selected_questions = random.sample(keys, total_questions)
    
    for index, key in enumerate(selected_questions):
        print(f"{index + 1}: {key}")
        ans = input(">> ").strip().lower()
        if ans == questions.get(key).lower():
            score += 1
    
    return score

def main():
    while True:
        score = python_trivia_game()
        print(f"Your score is out of 5/{score}")
        
        exit = input("Do you want to exit y/n: ").strip().lower()
        if exit == "y":
            break

if __name__ == "__main__":
    main()
