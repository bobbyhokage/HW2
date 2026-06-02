# Технологии программирования, БИ
## НИУ ВШЭ, 2025-26 учебный год
## Домашнее задание №2
## Объектно-ориентированное программирование. Тестирование. Работа с Git
Задание выполнил:
Лобанов Никита Александрович ББИ2501

## Система управления рецептами

Алгоритм управления ингредиентами, масштабирования порций и формирования списков покупок.

---

## Структура проекта

```
recipe_manager/
├── Recipes.py         # Классы Ingredient, Recipe, DietaryRecipe, ShoppingList
├── test_recipes.py    # Тесты (pytest)
├── requirements.txt   # Зависимости
├──.gitignore          # Файл .gitignore
└── README.md          # Этот файл
```

---

## Установка

1. Клонируйте репозиторий:

```bash
git clone <ваш-репозиторий>
cd recipe_manager
```

2. (Рекомендуется) Создайте виртуальное окружение:

```bash
python -m venv .venv
source .venv/bin/activate   # Linux / macOS
.venv\Scripts\activate      # Windows
```

3. Установите зависимости:

```bash
pip install -r requirements.txt
```

---

## Использование

```python
from recipes import Ingredient, Recipe, DietaryRecipe, ShoppingList

# Создание ингредиентов
ing1  = Ingredient("Мука",   300, "г")
ing2 = Ingredient("Томат",  200, "г")

# Создание рецепта
pizza = Recipe("Пицца Маргарита", [ing1, ing2])

# Масштабирование на 2 порции
pizza_x2 = pizza.scale(2)
print(pizza_x2)

# Диетический рецепт
vegan_pizza = DietaryRecipe("Веган-пицца", "веган", [flour, tomato])
print(vegan_pizza)

# Список покупок
sl = ShoppingList()
sl.add_recipe(pizza, portions=2)
sl.add_recipe(vegan_pizza, portions=1)
for item in sl.get_list():
    print(item)
```

---

## Запуск тестов

```bash
pytest test_recipes.py -v
```

---

## Автор

Лобанов Никита Александрович ББИ2501
