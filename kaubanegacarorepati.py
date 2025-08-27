# Create a program capable of displaying questions to the user like KBC.
# Use list data type to store the questions and their correct answer
# Display the final amount the person is taking home after playing the game.

import random

questions = [
    {
        "question": "Who is the founder of Microsoft?",
        "options": ["Steve Jobs", "Elon Musk", "Bill Gates", "Mark Zuckerberg"],
        "answer": "Bill Gates"
    },
    {
        "question": "What is the capital of France?",
        "options": ["London", "Berlin", "Paris", "Rome"],
        "answer": "Paris"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Earth", "Mars", "Jupiter", "Saturn"],
        "answer": "Mars"
    },
    {
        "question": "In which year did India get independence?",
        "options": ["1947", "1950", "1945", "1930"],
        "answer": "1947"
    }
]

prize_money = [1000, 5000, 10000, 50000]
lifeline_used = False

print("🎉 Welcome to KAUN BANEGA CROREPATI 🎉\n")

for i in range(len(questions)):
    q = questions[i]
    print(f"\nQuestion for ₹{prize_money[i]}:\n")
    print(q["question"])

    options = q["options"]
    random.shuffle(options)  # To randomize the option order
    for idx, opt in enumerate(options):
        print(f"{chr(65+idx)}. {opt}")
    
    # Ask for lifeline
    if not lifeline_used:
        use_lifeline = input("\nDo you want to use 50-50 lifeline? (yes/no): ").strip().lower()
        if use_lifeline == 'yes':
            lifeline_used = True
            correct = q["answer"]
            incorrect = [opt for opt in options if opt != correct]
            remaining = random.sample(incorrect, 1) + [correct]
            random.shuffle(remaining)
            print("\nOptions after 50-50 lifeline:")
            for idx, opt in enumerate(remaining):
                print(f"{chr(65+idx)}. {opt}")
    
    answer = input("\nEnter your answer (A/B/C/D) or 'quit' to exit: ").strip().upper()

    if answer == 'QUIT':
        print(f"\nYou quit the game. You won ₹{prize_money[i-1] if i > 0 else 0}.\n")
        break

    selected_option = options[ord(answer) - 65]

    if selected_option == q["answer"]:
        print("✅ Correct Answer!\n")
        if i == len(questions)-1:
            print(f"🏆 Congratulations! You won ₹{prize_money[i]}!")
    else:
        print(f"❌ Wrong Answer. The correct answer was: {q['answer']}")
        print(f"You won ₹{prize_money[i-1] if i > 0 else 0}.\n")
        break
