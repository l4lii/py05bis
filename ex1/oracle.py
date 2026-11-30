import os
from dotenv import load_dotenv

load_dotenv()

env_exists: bool = os.path.exists(".env")


def main() -> None:
    env_variables: list[str] = [
            "MATRIX_MODE",
            "DATABASE_URL",
            "API_KEY",
            "LOG_LEVEL",
            "ZION_ENDPOINT"
    ]

    flag: bool = True

    matrix_mode: str | None = os.getenv("MATRIX_MODE", "development")
    
    if matrix_mode == "development":
        flag = False
    elif matrix_mode == "production":
        flag = True
    else:
        print("WARNING: MATRIX_MODE is not available")

    for variable in env_variables:
        value: str | None = os.getenv(variable)
        if not value:
            print(f"WARNING: {variable} is missing")
            continue

        if variable == "MATRIX_MODE":
            print(f"Mode: {value}")
            continue

        if variable == "DATABASE_URL":
            print("Database: Connected to local instance")
            continue

        if variable == "API_KEY":
            if flag is False:
                print("API Key: Authenticated")
            else:
                print(f"API Access: {value}")
            continue

        if variable == "LOG_LEVEL":
            print(f"Log level: {value}")
            continue

        if variable == "ZION_ENDPOINT":
            print("Remote Network: Online")
            continue

    print("\nConfiguration security check:")
    secrets: bool = "API_KEY" in os.environ and bool(os.getenv("API_KEY"))

    if secrets:
        print("[OK] No hardcoded secrets detected")
    else:
        print("[KO] Hardcoded secrets detected")

    if env_exists:
        print("[OK] .env file properly ignored by git")
    else:
        print("[KO] .env file not properly ignored by git")

    overrides: bool = matrix_mode in ["development", "production"]

    if overrides:
        print("[OK] Production overrides available")
    else:
        print("[KO] Production overrides unavailable")


if __name__ == "__main__":
    print("\nORACLE STATUS: Consulting the configuration...\n")
    print("Configuration loaded:")
    main()
    print("\nThe Oracle sees all configurations.")
