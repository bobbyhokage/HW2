import idlelib.query
from enum import show_flag_values
from filecmp import DEFAULT_IGNORES

import pytest
from Recipes import Ingredient, Recipe, ShoppingList, DietaryRecipe

class TestIngredient:
    def test_init_valid(self):
        ing = Ingredient("Мука", 500, "г")
        assert ing.name == "Мука"
        assert ing.quantity == 500.0
        assert ing.unit == "г"
    def test_quantity_converted_to_float(self):
        ing = Ingredient("Помидоры", 5, "шт")
        assert isinstance(ing.quantity, float)
        assert ing.quantity == 5.0
    def test_quantity_setter_positive(self):
        ing = Ingredient("Мед", 20, "г")
        ing.quantity = 20
        assert ing.quantity == 20.0
    def test_quantity_setter_zero_raises(self):
        with pytest.raises(ValueError, match="Количество должно быть положительным"):
            Ingredient("Мука", 0, "г")
    def test_quantity_setter_negative_raises(self):
        with pytest.raises(ValueError, match="Количество должно быть положительным"):
            Ingredient("Мука", -1, "г")
    def test_str_format(self):
        ing = Ingredient("Мясо", 1000, "г")
        assert str(ing) == "Мясо: 1000.0 г"
    def test_repr_format(self):
        ing = Ingredient("Мясо", 1000, "г")
        assert repr(ing) == "Ingredient('Мясо', 1000.0, 'г')"
    def test_eq_same_name(self):
        a = Ingredient("Салат", 200, "г")
        b = Ingredient("Салат", 400, "г")
        assert a==b
    def test_eq_diff_unit(self):
        a = Ingredient("Салат", 400, "мг")
        b = Ingredient("Салат", 400, "г")
        assert a!=b
    def test_eq_diff_name(self):
        a = Ingredient("Мука", 200, "г")
        b = Ingredient("Салат", 200, "г")
        assert a!=b
    def test_eq_without_ingredients(self):
        ing = Ingredient("Мука", 200, "г")
        assert ing.__eq__("Мука")==NotImplemented

class TestRecipe:
    def test_init_empty_ingredients(self):
        recipe = Recipe("Маргарита")
        assert recipe.title == "Маргарита"
        assert recipe.ingredients == []
    def test_init_with_ingridients(self):
        ings = [Ingredient("Тесто", 300, "г"), Ingredient("Помидоры", 400, "г")]
        recipe = Recipe("Маргарита", ings)
        assert recipe.title == "Маргарита"
        assert len(recipe.ingredients) == 2
    def test_add_ingredient_new(self):
        recipe = Recipe("4 сыра")
        recipe.add_ingredient(Ingredient("Сыр", 3000, "г"))
        assert len(recipe.ingredients) == 1
    def test_add_ingridients_and_sum(self):
        recipe = Recipe("Маргарита")
        recipe.add_ingredient(Ingredient("Помидоры", 300,"г"))
        recipe.add_ingredient(Ingredient("Помидоры", 200, "г"))
        assert len(recipe.ingredients) == 1
        assert recipe.ingredients[0].quantity == 500.0
    def test_add_ingredients_with_diff_units(self):
        recipe = Recipe("Тесто")
        recipe.add_ingredient(Ingredient("Вода", 300, "мл"))
        recipe.add_ingredient(Ingredient("Вода", 1000, "л"))
        assert len(recipe.ingredients) == 2
    def test_is_valid_ratio_false_negative(self):
        assert Recipe.is_valid_ratio(-1) is False
    def test_is_valid_ratio_true(self):
        assert Recipe.is_valid_ratio(5) is True
        assert Recipe.is_valid_ratio(1.33) is True
    def test_is_valid_ratio_false_zero(self):
        assert Recipe.is_valid_ratio(0) is False
    def test_is_valid_ratio_false_without_number(self):
        assert Recipe.is_valid_ratio("1010") is False
        assert Recipe.is_valid_ratio(None) is False
    def test_scale_returns_new_recipe(self):
        recipe = Recipe("Пончик")
        recipe.add_ingredient(Ingredient("Сахарная пудра", 100, "г"))
        scaled = recipe.scale(4)
        assert scaled is not recipe
        assert recipe.ingredients[0].quantity == 400.0
    def test_scale_multiplies(self):
        recipe = Recipe("Карбонара")
        recipe.add_ingredient(Ingredient("Сыр", 200, "г"))
        recipe.add_ingredient(Ingredient("Бекон", 150, "г"))
        scaled = recipe.scale(10)
        assert scaled.ingredients[0].quantity == 2000.0
        assert scaled.ingredients[1].quantity == 1500.0
    def test_len(self):
        recipe = Recipe("Карбонара")
        assert len(recipe) == 0
        recipe.add_ingredient(Ingredient("Сыр", 1, "г"))
        recipe.add_ingredient(Ingredient("Бекон", 2, "г"))
        assert len(recipe) == 2
    def test_scale_invalid_ratio_raises(self):
        recipe = Recipe("Шаурма")
        recipe.add_ingredient(Ingredient("Натуральное мясо", 1, "г"))
        with pytest.raises(ValueError):
            recipe.scale(0)
        with pytest.raises(ValueError):
            recipe.scale(-2)
    def test_str_contains_title(self):
        recipe = Recipe("Бульон")
        recipe.add_ingredient(Ingredient("Вода", 2000, "г"))
        result = str(recipe)
        assert "Бульон" in result
        assert "Вода" in result

class TestShoppingList:
    def make_pizza(self):
        recipe = Recipe("Маргарита")
        recipe.add_ingredient(Ingredient("Тесто",300, "г"))
        recipe.add_ingredient(Ingredient("Помидоры", 400, "г"))
        return recipe
    def make_another_pizza(self):
        recipe = Recipe("4 сыра")
        recipe.add_ingredient(Ingredient("Тесто", 300, "г"))
        recipe.add_ingredient(Ingredient("Сыр", 700, "г"))
        return recipe
    def test_add_recipe_adds_items(self):
        sl = ShoppingList()
        sl.add_recipe(self.make_pizza(), 1)
        result = sl.get_list()
        names = [i.name for i in result]
        assert "Тесто" in names
        assert "Помидоры" in names
    def test_add_recipe_scales_portions(self):
        sl = ShoppingList()
        sl.add_recipe(self.make_pizza(), 2)
        result = {i.name: i.quantity for i in sl.get_list()}
        assert result["Тесто"] == 600.0
        assert result["Помидоры"] == 800.0
    def test_add_recipe_invalid_portions_raises(self):
        sl = ShoppingList()
        with pytest.raises(ValueError, match="Количество должно быть положительным"):
            sl.add_recipe(self.make_pizza(),0)
        with pytest.raises(ValueError):
            sl.add_recipe(self.make_pizza(), -1)
    def test_remove_recipe_removes_items(self):
        sl = ShoppingList()
        sl.add_recipe(self.make_pizza(), 1)
        sl.add_recipe(self.make_another_pizza(), 1)
        sl.remove_recipe("Маргарита")
        names = [i.name for i in sl.get_list()]
        assert "Помидоры" not in names
        assert "Сыр" in names
    def test_remove_recipe_nonexist(self):
        sl = ShoppingList()
        sl.add_recipe(self.make_pizza(),1)
        sl.remove_recipe("Несуществующий рецепт")
        assert len(sl.get_list()) == 2
    def test_get_list_sums_same_ingredients(self):
        sl = ShoppingList()
        sl.add_recipe(self.make_pizza(),1)
        sl.add_recipe(self.make_another_pizza(),1)
        result = {i.name: i.quantity for i in sl.get_list()}
        assert result["Тесто"] == 600.0
    def test_get_list_sorted_by_name(self):
        sl = ShoppingList()
        sl.add_recipe(self.make_pizza(),1)
        sl.add_recipe(self.make_another_pizza(),1)
        names = [i.name for i in sl.get_list()]
        assert names == sorted(names)
    def test_add_two_shopping_lists(self):
        sl1 = ShoppingList()
        sl1.add_recipe(self.make_pizza(),1)
        sl2 = ShoppingList()
        sl2.add_recipe(self.make_another_pizza(), 1)
        combined = sl1+sl2
        names = [i.name for i in combined.get_list()]
        assert "Помидоры" in names
        assert "Тесто" in names
        assert "Сыр" in names
    def test_add_does_not_modify_originals(self):
        sl1 = ShoppingList()
        sl1.add_recipe(self.make_pizza(),1)
        sl2 = ShoppingList()
        sl2.add_recipe(self.make_another_pizza(),1)
        _ = sl1+sl2
        assert len(sl1.get_list()) == 2
        assert len(sl2.get_list()) == 2
class TestDietaryRecipe:
    def test_init(self):
        recipe = DietaryRecipe("Салат", "веган")
        assert recipe.title == "Салат"
        assert recipe.diet_type == "веган"
        assert recipe.ingredients == []
    def test_scale_returns_dietary_recipe(self):
        recipe = DietaryRecipe("Салат", "веган")
        recipe.add_ingredient(Ingredient("Перец", 150, "г"))
        scaled = recipe.scale(3)
        assert isinstance(scaled, DietaryRecipe)
        assert scaled.diet_type == "веган"
    def test_scale_preserves_diet_type(self):
        recipe = DietaryRecipe("Смузи", "кето")
        recipe.add_ingredient(Ingredient("Авокадо", 1, "шт"))
        scaled = recipe.scale(4)
        assert scaled.diet_type == "кето"
        assert scaled.ingredients[0].quantity == 4.0
    def test_str_contains_diet_type_prefix(self):
        recipe = DietaryRecipe("Пицца", "веган")
        assert "[веган]" in str(recipe)
        assert "Пицца" in str(recipe)