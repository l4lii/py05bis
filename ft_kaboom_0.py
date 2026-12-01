from alchemy import grimoire


def main() -> None:
    print("Testing record light spell: ", end="")
    print(grimoire.light_spell_record("porco dio's", "air"))


if __name__ == "__main__":
    print("=== Kaboom 0 ===")
    print("Using grimoire module directly")
    main()
