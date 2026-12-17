"""Order pricing: bulk discounts and tax."""

from __future__ import annotations

# minimum quantity -> discount rate; the highest tier reached applies
BULK_TIERS: tuple[tuple[int, float], ...] = ((100, 0.15), (50, 0.10), (10, 0.05))


def bulk_discount(quantity: int) -> float:
    if quantity < 0:
        raise ValueError("quantity must be non-negative")
    for minimum, rate in BULK_TIERS:
        if quantity >= minimum:
            return rate
    return 0.0


def order_total(unit_price: float, quantity: int, tax_rate: float = 0.0) -> float:
    """Price for `quantity` units after the bulk discount, plus tax, rounded to cents."""
    if unit_price < 0:
        raise ValueError("unit_price must be non-negative")
    if not 0 <= tax_rate < 1:
        raise ValueError("tax_rate must be in [0, 1)")
    subtotal = unit_price * quantity * (1 - bulk_discount(quantity))
    return round(subtotal * (1 + tax_rate), 2)


def apply_coupon(total: float, percent_off: float) -> float:
    """Apply a percentage coupon to an order total."""
    return total - total * percent_off / 100


def split_payment(total: float, parts: int) -> list[float]:
    """Split a total into `parts` equal instalments."""
    share = round(total / parts, 2)
    return [share] * parts
