# Create a program capable of displaying questions to the user like KBC. 
# Use List data type to store the questions and their correct answers. 
# Display the final amount the person is taking home after playing the game.

question_list = ["Since its inception, which category of the Nobel Prize has been awarded every single year?"]
answer_list = ["A. Chemistry", "B. Physics", "C. Peace", "D. Economics"]

print("Welcome to KBC")
print("Question: ", question_list[0])
for option in answer_list:
    print(" ", option)

while True:
    answer = input("Enter your answer: (A/B/C/D) ").upper().strip()
    if answer in ['A', 'B', 'C', 'D']:
        break
    else:
        print("Invalid input! Please enter only A, B, C or D. Try again.")

if answer == 'D':
    print("Correct")
    print("Explanation: A contestant on KBC Season 11 guessed Physics, but the correct answer was Economics because the Nobel Memorial Prize in Economic Sciences has been awarded every year since it was established.")
else:
    print("Incorrect")
    print("Try Again. Sending you back to the question.")
