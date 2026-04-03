from inventory_models.eoq import eoq

def test_eoq():
    q = eoq(1200, 50, 2)
    assert q > 0