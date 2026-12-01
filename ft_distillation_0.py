from alchemy.potions import healing_potion, strength_potion


def main() -> None:
    print("Testing healing_potion: ", end="")
    print(healing_potion())
    print("Testing strength_potion: ", end="")
    print(strength_potion())


if __name__ == "__main__":
    print("=== Distillation 0 ===")
    print("Direct access to alchemy/potions.py")
    main()
