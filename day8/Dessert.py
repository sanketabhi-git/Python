from abc import ABC, abstractmethod
class Dessert(ABC):
    count=0
    cost=0
    def __init__(self,name):
        self.name=name
        Dessert.count+=1

    @staticmethod
    def getCount():
        return Dessert.count

    @abstractmethod
    def calculate(self):
        pass

    @staticmethod
    def getTotalBill():
        return Dessert.cost

class Candies(Dessert):
    def __init__(self,name,gms,price):
        super().__init__(name)
        self.gms=gms
        self.price=price
        Dessert.cost += self.calculate()

    def calculate(self):
        return (self.gms*self.price)/1000

class Cookies(Dessert):
    def __init__(self,name,unit,price):
        super().__init__(name)
        self.price=price
        self.unit=unit
        Dessert.cost += self.calculate()

    def calculate(self):
        return (self.price*self.unit)/12

class Icecream(Dessert):
    def __init__(self,name,unit,price,toppings):
        super().__init__(name)
        self.price=price
        self.unit=unit
        self.toppings=toppings
        Dessert.cost += self.calculate()

    def calculate(self):
        return ((self.price * self.unit)+self.toppings)

class Checkout:
    dessert_items = [
        Candies("Mint", 500, 500),
        Cookies("Chcochip", 36, 100),
        Icecream("vanilla", 5, 50,50)
    ]


    for item in dessert_items:
        print(f"Name: {item.name}")
        print(f"This item's Cost: {item.calculate():.2f}\n")
        dessert_items.remove(item)


    print("------------------------------")
    print(f"Total Items Count: {Dessert.getCount()}")
    print(f"Total Bill: {Dessert.getTotalBill():.2f}")
