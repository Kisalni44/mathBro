import random  # import random module


def generate_questions(mode="d"):
    """this function will asign how many numbers that and how many questions  will genarete with operator base on the mode"""

    upper_bound = 5
    operands = ["+"]
    number_of_questions = 3
    if mode == "d":
        upper_bound = 5
        operands = ["+"]
        number_of_questions = 3
    elif mode == "e":
        upper_bound = 10
        operands = ["+", "-"]
        number_of_questions = 5
    elif mode == "m":
        upper_bound = 10
        operands = ["+", "-"]
        number_of_questions = 10
    elif mode == "h":
        upper_bound = 20
        operands = ["+", "-", "*"]
        number_of_questions = 10
    questions = []
    for i in range(number_of_questions):
        operand = random.choice(operands)
        question = generate_question(upper_bound, operand)
        questions.append(question)
    return questions


def generate_question(
    upper_bound, operand
):  # This function is passing upper_bound and operand arguments
    """this function randomly give two numbers to the variable name called a and b and do the calclulation to get the answers based on operators"""

    a, b = (
        random.randint(0, upper_bound + 1),
        random.randint(0, upper_bound + 1),
    )  # Randomly give numbers in mentioned range

    # Calculate the answer
    answer = 0
    if operand == "+":
        answer = a + b
    elif operand == "-":
        answer = a - b
    elif operand == "*":
        answer = a * b
    return [
        a,
        b,
        operand,
        answer,
    ]  # Return the a and b variables as well as oparnd and the answer
