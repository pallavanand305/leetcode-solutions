# 1357. Apply Discount Every n Orders (Medium)
# https://leetcode.com/problems/apply-discount-every-n-orders/

from typing import List

class Cashier:
    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.discount = discount
        self.price_map = dict(zip(products, prices))
        self.count = 0

    def getBill(self, product: List[int], amount: List[int]) -> float:
        self.count += 1
        bill = sum(self.price_map[p] * a for p, a in zip(product, amount))
        if self.count % self.n == 0:
            bill *= (100 - self.discount) / 100
        return float(bill)
