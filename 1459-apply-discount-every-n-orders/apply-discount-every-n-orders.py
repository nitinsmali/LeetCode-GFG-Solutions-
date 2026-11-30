class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.customer_count = 0
        # Map each product ID to its corresponding price
        self.price_map = dict(zip(products, prices))

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1
        
        # Calculate the base total
        total = sum(self.price_map[p] * a for p, a in zip(product, amount))
        
        # Apply the percentage discount on every n-th customer
        if self.customer_count % self.n == 0:
            total *= (100 - self.discount) / 100
            
        return float(total)
