"""A plausible but WRONG implementation of examples/pricing/spec.yaml.

Seeded bugs (the kind of mistakes that slip through code review):
  1. free shipping uses '>' instead of '>='           (boundary bug, REQ-PRC-006)
  2. the discount is not capped at the subtotal        (REQ-PRC-005)
"""

RANK_RATE_PERCENT = {"NONE": 0, "SILVER": 5, "GOLD": 10}


def calc_order_total(subtotal: int, rank: str, coupon: bool) -> dict:
    if subtotal < 0:
        raise ValueError("negative subtotal")
    discount = subtotal * RANK_RATE_PERCENT[rank] // 100
    if coupon:
        discount += 500
    after_discount = subtotal - discount
    shipping = 0 if after_discount > 5000 else 800
    return {"discount": discount, "shipping": shipping, "total": after_discount + shipping}
