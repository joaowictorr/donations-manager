class InventoryManager:
    def __init__(self):
        self.items = {}

    def add_item(self, name: str, quantity: int):
        if quantity < 0:
            raise ValueError("A quantidade não pode ser negativa.")
        self.items[name] = self.items.get(name, 0) + quantity
        return self.items[name]

    def remove_item(self, name: str, quantity: int):
        if name not in self.items or self.items[name] < quantity:
            raise ValueError("Estoque insuficiente ou item inexistente.")
        self.items[name] -= quantity
        return self.items[name]

    def list_items(self):
        return self.items