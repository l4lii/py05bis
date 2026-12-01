from .light_validator import validate_ingredients


def light_spell_allowed_ingredients() -> list[str]:
    ingre: list[str] = ["earth", "air", "fire", "water"]
    return ingre


def light_spell_record(spell_name: str, ingredients: str) -> str:
    val = validate_ingredients(ingredients)
    if val == "VALID":
        return f"Spell recorded: {spell_name} ({ingredients} - VALID)"
    else:
        return f"Spell non recorded: {spell_name} ({ingredients} - REJECTED)"
