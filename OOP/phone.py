from item import Item

class Phone(Item):
    all = []

    def __init__(self, name: str, price: float, quantity=0, broken_phones=0):
        super().__init__(name, price, quantity)
        # Assigning attributes in sub class
        assert broken_phones >= 0, f"Broken phones {broken_phones} is not >= 0"
        self.broken_phones = broken_phones
        # Actions to execute
        Phone.all.append(self)

    def __repr__(self):
        return f"Phone('{self.name}', {self.price}, {self.quantity}, {self.broken_phones})"