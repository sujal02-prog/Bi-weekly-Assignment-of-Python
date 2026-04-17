'''
Description: Manages a collection of Dish objects using a Cookbook class.
'''

#Dish class created
class Dish:
    def __init__(self, dish_id, dish_name, ingredients, instructions): 
        self.dish_id = dish_id
        self.dish_name = dish_name
        self.ingredients = ingredients
        self.instructions = instructions

#Cookbook class created
class Cookbook:
    def __init__(self):
        self.dishes = []

    def add_dish(self, dish):
        self.dishes.append(dish)

    def show_all(self):
        for d in self.dishes:
            print(f"\nID: {d.dish_id}")
            print(f"Name: {d.dish_name}")
            print(f"Ingredients: {d.ingredients}")
            print(f"Instructions: {d.instructions}")

#m1 object created
m1 = Cookbook()
d1 = Dish(101, "Ramen", "Water, Noodles, Spices", "Boil and mix.") #d1 object sending property values to dish class
m1.add_dish(d1)
m1.show_all()