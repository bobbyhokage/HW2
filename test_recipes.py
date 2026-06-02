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