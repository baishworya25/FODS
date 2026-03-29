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

    def show_all(self):
        for d in self.dishes:
            print(f"Dish: {d.dish_name} | Id: {d.dish_id}")

if __name__ == "__main__":
    my_cookbook = Cookbook()
    d1 =  Dish("001", "Pasta", "Water, flour", "Boil and mix.")
    my_cookbook.add_dish(d1)
    my_cookbook.show_all()

