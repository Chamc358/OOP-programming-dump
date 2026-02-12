class Pizza:
    
    valid_toppings = {'cheese', 'pepperoni',
                      'mushrooms', 'olives'}
    
    def __init__(self, size):
        self.size = size
        self._toppings = set()
        
    @property
    def toppings(self):
        return self._toppings
    
    def add_topping(self, topping):
        if topping in self.valid_toppings:
            self._toppings.add(topping)

class StuffedCrustPizza(Pizza):
    def __init__(self, size, crust):
        self._crust = crust
        super().__init__(size)
        
StuffedCrustPizza()
    
    
def test_pizza():
    pizza = Pizza("large")
    pizza.add_topping("pepperoni")
    print(pizza.toppings)
    
test_pizza()