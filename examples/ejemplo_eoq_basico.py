from inventory_models.eoq import eoq

D = 1200
K = 50
h = 2

q = eoq(D, K, h)
print(f"EOQ = {q:.4f}")