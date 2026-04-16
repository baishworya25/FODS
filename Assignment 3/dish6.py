'''
This program implements a basic digital cookbook system using Object-Oriented Programming (OOP).
It defines a 'Dish' class to store recipe details and a 'Cookbook' class to manage a collection
of these dishes. The script demostrates how to instantiate objects, store them in a list,
and iterate through that list to display information.
'''

class Dish:
    def __init__(self, dish_id, dish_name, ingredients, instructions):
        self.dish_id = dish_id
        self.dish_name = dish_name
        self.ingredients = ingredients
        self.instructions = instructions

class Cookbook:
    def __init__(self):
        self.dishes = []

    def add_dish(self, dish):
        self.dishes.append(dish)
        # Match the "Added: Name" output in your screenshot
        print(f"Added: {dish.dish_name}")

    def show_all(self):
        # Header formatting
        print("\n==========================================")
        print("MY COOKBOOK")
        print("==========================================")
        
        for d in self.dishes:
            print(f"ID: {d.dish_id}")
            print(f"Dish Name: {d.dish_name}")
            print(f"Ingredients: {d.ingredients}")
            print(f"Instructions: {d.instructions}")
            print("------------------------------------------")

if __name__ == "__main__":
    my_cookbook = Cookbook()

    # Create Pasta
    d1 = Dish("D001", "Pasta", ['noodles', 'sauce', 'cheese'], "Boil noodles, add sauce")
    my_cookbook.add_dish(d1)

    # Create Salad
    d2 = Dish("D002", "Salad", ['lettuce', 'tomato', 'cucumber'], "Chop and mix")
    my_cookbook.add_dish(d2)

    # Show the formatted output
    my_cookbook.show_all()