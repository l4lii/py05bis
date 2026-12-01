from .dark_spellbook import dark_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    allowed_ingredients = dark_spell_allowed_ingredients()
    for i in allowed_ingredients:
        if i in ingredients.lower():
            return "VALID"
    return "INVALID"
