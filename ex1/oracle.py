import os
from dotenv import load_dotenv


def main() -> None:
    load_dotenv()
    mode: str = os.getenv("MATRIX_MODE", "development")
    print(f"Mode: {mode}")


if __name__ == "__main__":
    main()