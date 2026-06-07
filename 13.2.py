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
        
restaurant1 = Restaurant("Итальянский дворик", "Итальянская")
restaurant2 = Restaurant("Суши Мастер", "Японская")
restaurant3 = Restaurant("Мексиканский патруль", "Мексиканская")

restaurant1.describe_restaurant()
restaurant2.describe_restaurant()
restaurant3.describe_restaurant()
