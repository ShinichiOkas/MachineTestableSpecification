"""Reference implementation of examples/pricing/spec.yaml (correct)."""

RANK_RATE_PERCENT = {"NONE": 0, "SILVER": 5, "GOLD": 10}
COUPON_AMOUNT = 500
FREE_SHIPPING_THRESHOLD = 5000
SHIPPING_FEE = 800


def calc_order_total(subtotal: int, rank: str, coupon: bool) -> dict:
    if subtotal < 0:
        raise ValueError(f"subtotal must not be negative: {subtotal}")
    discount = subtotal * RANK_RATE_PERCENT[rank] // 100
    if coupon:
        discount += COUPON_AMOUNT
    discount = min(discount, subtotal)
    after_discount = subtotal - discount
    shipping = 0 if after_discount >= FREE_SHIPPING_THRESHOLD else SHIPPING_FEE
    return {"discount": discount, "shipping": shipping, "total": after_discount + shipping}
