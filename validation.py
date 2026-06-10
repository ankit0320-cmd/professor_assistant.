# Module for validation

def validate_file(path):

    try:
        file = open(path, "r")
        file.close()
        return True

    except FileNotFoundError:
        return False


def validate_question_count(requested, available):

    if requested <= available:
        return True

    else:
        return False