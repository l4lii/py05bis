from alchemy.grimoire.dark_validator import validate_ingredients


def dark_spell_allowed_ingredients() -> list[str]:
    dark_ingredients: list[str] = ["bats", "frogs", "arsenic", "eye-ball"]
    return dark_ingredients


def dark_spell_record(spell_name: str, ingredients: str) -> str:
    val = validate_ingredients(ingredients)
    if val == "VALID":
        return ("The spell in valid!")
    else:
        return ("The spell is not valid ;(")
