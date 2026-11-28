import os
from dotenv import load_dotenv


def main() -> None:
    load_dotenv()
    os.getenv("MATRIX_MODE")


if __name__ == "__main__"