import random

class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.rating = round(random.uniform(1.0, 5.0), 1)
        
    def describe_restaurant(self):
        print(f"Ресторан: {self.restaurant_name}")
        print(f"Тип кухни: {self.cuisine_type}")
        print(f"Рейтинг: {self.rating}")
        print("-" * 30)
        
    def open_restaurant(self):
        print(f"Ресторан {self.restaurant_name} открыт! Добро пожаловать!\n")
        
    def update_rating(self, new_rating):
        self.rating = new_rating
        print(f"Рейтинг ресторана {self.restaurant_name} обновлён до {self.rating}")

newRestaurant = Restaurant("Бургер Кинг", "Американская")
print(f"Старый рейтинг: {newRestaurant.rating}")
newRestaurant.update_rating(4.7)
newRestaurant.describe_restaurant()
