import alchemy


def main() -> None:
    try:
        print("Testin creat_air: ", end="")
        print(alchemy.create_air())
        print("Now show that not all functions can be reached")
        print("This will raise an exception")
        print(alchemy.create_earth())
    except AttributeError as e:
        print("[ERROR] - controlla bene alchemy/__init__.py ...."
              f"\n   {e}")


if __name__ == "__main__":
    print("=== Alembic 1 ===")
    print("Accessing the alchemy module using 'import alchemy'")
    main()
