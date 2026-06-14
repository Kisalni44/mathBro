import datetime  # Import the datetime inbuit function to display the date and time in session


def format_results(sessions, mode_text):
    """This function will save the the session with date and time"""

    report = f"""Date: {datetime.datetime.now().strftime("%Y-%m-%d")} 
Time: {datetime.datetime.now().strftime("%H:%M:%S")}\n\n"""  # Display the date and the time
    # Use a loop to show the sessions with their details
    for i, session in enumerate(sessions):
        report += f"Session {i+1}\nResult sheet\n\n"  # Display the Result sheet
        correct_answer = 0
        for result in session:
            if result[0]:
                correct_answer += 1
            a, b, operand, answer, user_answer = result[1]
            report += (
                "√" if result[0] else "X"
            )  # Mark the answers and display "√" if the ansewer is correct and display "X" if the answer is incorrect
            report += f" {a} {operand} {b} = {user_answer}"
            if result[0]:
                report += "\n"
            else:
                report += f" correct answer is {answer}\n"
        report += f"\nTotal questions: {len(session)}\n"
        report += f"Correct answers: {correct_answer}\n"
        report += f"Marks: {correct_answer/len(session) * 100:.2f}%\n"
        report += f"Mode: {mode_text.upper()}\n\n"
    return report
