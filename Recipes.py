class Ingredient:
    def __init__(self, name: str, quantity: float, unit: str):
        self.name = name
        self.quantity = quantity
        self.unit = unit
    @property
    def quantity(self):
        return self._quantity
    @quantity.setter
    def quantity(self, value):
        value = float(value)
        if value<=0:
            raise ValueError("Ошибка: количество должно быть положительным числом")
        self._quantity = value
    def __str__(self):
        return f"{self.name}: {self.quantity} {self.unit}"
    def __repr__(self):
        return f"Ingredient ('{self.name}', {self.quantity}, '{self.unit}')"
    def __eq__(self, other: object):
        if not isinstance(other, Ingredient):
            return NotImplemented
        return self.name == other.name and self.unit == other.unit

class Recipe:
    def __init__(self, title: str, ingredients: list[Ingredient] | None = None):
        self.title = title
        self.ingredients = ingredients
        if ingredients:
            for ingredient in ingredients:
                self.add_ingredient(ingredient)
    def add_ingredient(self, ingredient: Ingredient):
        for existing in self.ingredients:
            existing.quantity+=ingredient.quantity
            return
        self.ingredients.append(Ingredient(ingredient.name, ingredient.quantity, ingredient.unit))
    @staticmethod
    def is_valid_ratio(ratio):
        return isinstance(ratio, (int,float)) and ratio>0
    def scale(self, ratio: float):
        if not Recipe.is_valid_ratio(ratio):
            raise ValueError("Коэффициент должен быть положительным числом")
        scaled = Recipe(self.title)
        for ingredient in self.ingredients:
            scaled.ingredients.append(Ingredient(ingredient.name, ingredient.quantity*ratio, ingredient.unit))
        return scaled
    def __len__(self):
        return len(self.ingredients)
    def __str__(self):
        lines = [f"Рецепт: {self.title}"]
        if self.ingredients:
            lines.append("Ингредиенты:")
            for ingredient in self.ingredients:
                lines.append(f" + {ingredient}")
        else:
            lines.append("Ингредиенты отсутствуют")
        return '\n'.join(lines)
class ShoppingList:

