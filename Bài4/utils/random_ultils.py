import random
import string


def generate_assignment_code():
    print("\n--- SINH MÃ BÀI TẬP ---")

    characters = string.ascii_uppercase + string.digits

    random_chars = random.choices(characters, k=4)

    suffix = "".join(random_chars)

    assignment_code = f"PY-{suffix}"

    print(f"Mã bài tập của bạn là: {assignment_code}")