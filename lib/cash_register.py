#!/usr/bin/env python3


class CashRegister:
  def __init__(self, discount=0 ):
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

  @property
  def discount(self):
    return self._discount

  @discount.setter
  def discount(self, value):
      if isinstance(value, int) and 0 <= value <= 100:
          self._discount = value
      else:
          print("Not valid discount")
          self._discount = 0

  def add_item(self, item, price, quantity=1):
      self.total += price * quantity

      # Add the item to the items list for each quantity
      for _ in range(quantity):
          self.items.append(item)

      # Store transaction details for voiding later
      self.previous_transactions.append({
          "item": item,
          "price": price,
          "quantity": quantity
      })

  def apply_discount(self):
      if self.discount > 0:
          self.total -= self.total * (self.discount / 100)
          print(f"After the discount, the total comes to ${self.total:g}.")
      else:
          print("There is no discount to apply.")

  def void_last_transaction(self):
      if self.previous_transactions:
          transaction = self.previous_transactions.pop()

          # Subtract the last transaction from the total
          self.total -= transaction["price"] * transaction["quantity"]

          # Remove the corresponding items
          for _ in range(transaction["quantity"]):
              self.items.remove(transaction["item"])
