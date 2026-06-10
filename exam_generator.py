# Module for generating exams

from random import randint


def create_exam(question_answers,
                number_of_questions,
                output_file):

    # Store selected question indexes
    selected_indexes = []

    # Open output file
    with open(output_file, "w") as file:

        count = 0

        # Continue until enough questions are selected
        while count < number_of_questions:

            # Generate random index
            random_index = randint(
                0,
                len(question_answers) - 1
            )

            # Avoid duplicate questions
            if random_index not in selected_indexes:

                selected_indexes.append(random_index)

                question, answer = question_answers[random_index]

                # Write question and answer
                file.write(question + "\n")
                file.write(answer + "\n\n")

                count += 1