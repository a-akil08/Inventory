import csv
class Item:
    all = []
    
    def __init__(self, name: str, price: float, quantity=0):
        # Assigning attributes in class
        self.name = name
        self.quantity = quantity
        self.price = price
        
        # Validation of received arguments
        assert price >= 0, f"price {price} is not >= 0"
        assert quantity >= 0, f"quantity {quantity} is not >= 0"
        
        # Actions to execute
        Item.all.append(self)
    def calculate_total_price(self):
        return self.quantity * self.price
    
    def __repr__(self):
        return f"Item('{self.name}', {self.price}, {self.quantity})"
    
    @classmethod
    def instantiate_from_csv(cls):
        with open('items.csv', 'r') as f:
            reader = csv.DictReader(f)
            items = list(reader)
            for item in items:
                Item(
                    name=item.get('name'),
                    price=float(item.get('price')),
                    quantity=int(item.get('quantity')),
                )
    @staticmethod
    def is_integer(num):
        if isinstance(num,float):
            return num.is_integer()
        elif isinstance(num, int):
            return True
        else:
            return False
