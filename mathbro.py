import sys
import datetime
import random
from question_generate import (
    generate_questions,
)  # Import generate question function to generate question based on the mode and the range
from results_format import (
    format_results,
)  # Import format session function to display the session details


# --------------------------Main Program----------------------------------------------------------------
def main():
    args = sys.argv
    print("""
           -   -       _
           | \\/ |     |-)
           |    |ATHS |-)RO
                   +-*
            """)
    print("Welcome to Mathsbro!\nGood Luck...")  # Display a Title for the game

    mode = args[1][1:] if len(args) > 1 else "d"
    playing = True
    mode_text = "demo"  # Check the game mode
    if mode == "e":
        mode_text = "easy"
    elif mode == "m":
        mode_text = "medium"
    elif mode == "h":
        mode_text = "hard"
    print(
        f"You are playing {mode_text} mode"
    )  # Display the current game mode the user play
    sessions = []
    # Display the question based on mode and the range using a loop
    while playing:
        questions = generate_questions(mode)
        results = []
        for question in questions:
            a, b, operand, answer = question
            user_answer = int(
                input(f"question {a} {operand} {b} = ")
            )  # Question with two random numbers and a random operator
            results.append(
                [user_answer == answer, [*question, user_answer]]
            )  # Append the user answers to the results list
        sessions.append(results)  # Append the results to the sessions list

        # Ask user whether they want to play the game again or not
        play_again = input("Do you want to play again? (yes/no) ")
        # If user inputs "yes" then the loop will continue and if the user inputs "no"then the game will stop and will display the results
        playing = play_again.lower() == "yes"
        print(
            "----------------------------------------"
        )  # Display a line after one session

    report = format_results(sessions, mode_text)
    print(report)  # Display the results after all the sessions

    current_time = datetime.datetime.now().strftime("%Y%m%d_%H%M")
    random_file_id = random.randint(0, 1000)
    filename = f"""Mathbro_Session_{current_time}_{random_file_id:03d}.txt"""  # save all the session in a file and save it with the date time and with three random numbers
    with open(
        filename, "w", encoding="utf-8"
    ) as file:  # Open the file in writting mode
        file.write(report)


main()  # Call the main function
