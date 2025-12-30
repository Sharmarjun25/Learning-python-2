questions = [
    ["What is the capital of India?", "A. Mumbai", "B. Delhi", "C. Kolkata", "D. Chennai"],
    ["Who developed the Python programming language?", "A. Guido van Rossum", "B. James Gosling", "C. Dennis Ritchie", "D. Bjarne Stroustrup"],
    ["Which planet is known as the Red Planet?", "A. Earth", "B. Mars", "C. Venus", "D. Jupiter"],
    ["What is the national animal of India?", "A. Lion", "B. Elephant", "C. Tiger", "D. Leopard"],
    ["Who is known as the ‘Missile Man of India’?", "A. Ratan Tata", "B. APJ Abdul Kalam", "C. Homi Bhabha", "D. Vikram Sarabhai"],
    ["What is the square root of 144?", "A. 11", "B. 12", "C. 13", "D. 14"],
    ["In which year did India get independence?", "A. 1945", "B. 1946", "C. 1947", "D. 1950"],
    ["Who wrote the Indian national anthem?", "A. Rabindranath Tagore", "B. Bankim Chandra Chatterjee", "C. Mahatma Gandhi", "D. Jawaharlal Nehru"],
    ["Which is the largest ocean in the world?", "A. Atlantic Ocean", "B. Indian Ocean", "C. Arctic Ocean", "D. Pacific Ocean"],
    ["What is H2O commonly known as?", "A. Oxygen", "B. Hydrogen", "C. Water", "D. Salt"]
]
answers = ["B", "A", "B", "C", "B", "B", "C", "A", "D", "C"]
prizes = [1000, 2000, 3000, 5000, 10000, 20000, 40000, 80000, 160000, 320000]

total_amount = 0

print("\n Welcome to the KBC game!")

for i in range(len(questions)):
    print("\nQuestion{i+1}: questions[i][0]")
    for j in range(1,5):
        print(questions[i][j])

answer = input("Enter your answer (A/B/C/D):").upper()
if answer == answer[i]:
    print("Correct!")
    total_amount = total_amount+prizes[i]
    print("Total amount is : ", total_amount)
else:
    print("Sorry, Wrong answer!")
    print("Your total amount is:", total_amount)

else:
    print("Sorry, Wrong answer")