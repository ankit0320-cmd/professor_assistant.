# Professor Assistant Version 1.0

# Import functions from modules
from question_bank import read_question_bank
from exam_generator import create_exam
from validation import validate_file
from validation import validate_question_count


def main():

    # Welcome message
    print("Welcome to Professor Assistant version 1.0.")

    name = input("Please Enter Your Name: ")

    # Display greeting
    print(
        f"Hello Professor {name}, I am here to help you create exams from a question bank."
    )

    # Main program loop
    while True:

        choice = input(
            "Do you want me to help you create an exam (Yes to proceed | No to quit the program)? "
        )

        if choice.lower() == "no":

            print(
                f"Thank you professor {name}. Have a good day!"
            )

            break

        # Ask for question bank path
        path = input(
            "Please Enter the Path to the Question Bank: "
        )

        # Validate file path
        if not validate_file(path):

            print("Question bank file not found.")

            continue

        # Read question bank
        question_answers = read_question_bank(path)

        print(
            "Yes, indeed the path you provided includes questions and answers."
        )

        try:

            # Ask number of questions
            number_of_questions = int(
                input(
                    "How many question-answer pairs do you want to include in your exam? "
                )
            )

        except ValueError:

            print(
                "Please enter a valid number."
            )

            continue

        # Validate question count
        if not validate_question_count(
                number_of_questions,
                len(question_answers)
        ):

            print(
                "The question bank does not contain enough questions."
            )

            continue

        # Ask output file name
        output_file = input(
            "Where do you want to save your exam? "
        )

        # Generate exam
        create_exam(
            question_answers,
            number_of_questions,
            output_file
        )

        print(
            f"Congratulations Professor {name}. "
            f"Your exam is created and saved in {output_file}."
        )


# Start program
main()