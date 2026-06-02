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
            raise ValueError("Количество должно быть положительным числом")
        self._quantity = value
    def __str__(self):
        return f"{self.name}: {self.quantity} {self.unit}"
    def __repr__(self):
        return f"Ingredient('{self.name}', {self.quantity}, '{self.unit}')"
    def __eq__(self, other: object):
        if not isinstance(other, Ingredient):
            return NotImplemented
        return self.name == other.name and self.unit == other.unit

class Recipe:
    def __init__(self, title: str, ingredients: list[Ingredient] | None = None):
        self.title = title
        self.ingredients = []
        if ingredients:
            for ingredient in ingredients:
                self.add_ingredient(ingredient)
    def add_ingredient(self, ingredient: Ingredient):
        for existing in self.ingredients:
            if existing==ingredient:
                existing.quantity+=ingredient.quantity
                return
        self.ingredients.append(Ingredient(ingredient.name, ingredient.quantity, ingredient.unit))
    @staticmethod
    def is_valid_ratio(ratio):
        return isinstance(ratio, (int,float)) and ratio>0
    def scale(self, ratio: float):
        if not Recipe.is_valid_ratio(ratio):
            raise ValueError("Коэффициент должен быть положительным числом")
        for ingredient in self.ingredients:
            ingredient.quantity*=ratio
        scaled = Recipe(self.title)
        for ingredient in self.ingredients:
            scaled.ingredients.append(Ingredient(ingredient.name, ingredient.quantity, ingredient.unit))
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
    def __init__(self):
        self._items: list[tuple[Ingredient, str]] = []
    def add_recipe(self, recipe: Recipe, portions: float):
        if portions<=0:
            raise ValueError("Количество порций должно быть положительным")
        scaled = recipe.scale(portions)
        for ingredient in scaled.ingredients:
            self._items.append((Ingredient(ingredient.name, ingredient.quantity, ingredient.unit), recipe.title))
    def remove_recipe(self, title: str):
        self._items = [(ingredient, recipe_title) for ingredient, recipe_title in self._items if recipe_title!=title]
    def get_list(self):
        totals: dict[tuple[str, str], float] = {}
        for ingredient, _ in self._items:
            key = (ingredient.name, ingredient.unit)
            totals[key] = totals.get(key, 0.0)+ingredient.quantity
        result = [Ingredient(name, quantity, unit) for (name, unit), quantity in totals.items()]
        result.sort(key=lambda i: i.name)
        return result
    def __add__(self, other: "ShoppingList"):
        if not isinstance(other, ShoppingList):
            return NotImplemented
        new_list = ShoppingList()
        new_list._items = list(self._items)+list(other._items)
        return new_list

class DietaryRecipe(Recipe):
    def __init__(self, title: str, diet_type: str, ingredients: list[Ingredient] | None = None):
        super().__init__(title, ingredients)
        self.diet_type = diet_type
    def scale(self, ratio: float):
        base = super().scale(ratio)
        scaled = DietaryRecipe(base.title, self.diet_type)
        scaled.ingredients = base.ingredients
        return scaled
    def __str__(self):
        parent_str = super().__str__()
        lines = parent_str.split('\n')
        lines[0] = f"[{self.diet_type}] {self.title}"
        return "\n".join(lines)

