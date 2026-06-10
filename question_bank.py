def read_question_bank(path):

    question_answers = []

    with open(path, "r") as file:
        lines = [line.strip() for line in file if line.strip()]

    for i in range(0, len(lines), 2):
        question = lines[i]
        answer = lines[i + 1]

        question_answers.append((question, answer))

    return question_answers