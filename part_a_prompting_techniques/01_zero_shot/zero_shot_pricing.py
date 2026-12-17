"""Zero-shot output: tiered pricing calculator.

Generated from a single instruction with no examples and no requested
decomposition. Typical of zero-shot output: one function does everything,
the result is a plain dict, and there is only a top-level docstring.
"""
from decimal import Decimal, ROUND_HALF_UP

TIER_RATES = [(9, Decimal("12.00")), (49, Decimal("10.00")), (199, Decimal("8.00"))]
TOP_RATE = Decimal("6.00")


def calculate_price(quantity, customer_tier, coupon_code=None):
    """Calculate graduated tiered pricing with optional VIP/coupon discounts."""
    if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity < 1:
        raise ValueError(f"quantity must be a positive integer, got {quantity!r}")

    tier = customer_tier.lower() if isinstance(customer_tier, str) else customer_tier
    if tier not in ("standard", "vip"):
        raise ValueError(f"customer_tier must be 'standard' or 'vip', got {customer_tier!r}")

    coupon = coupon_code.lower() if isinstance(coupon_code, str) else coupon_code
    if coupon is not None and coupon != "save5":
        raise ValueError(f"coupon_code must be None or 'SAVE5', got {coupon_code!r}")

    remaining = quantity
    subtotal = Decimal("0.00")
    upper_bound = 0
    breakdown = []
    for bound, rate in TIER_RATES:
        band_size = bound - upper_bound
        take = min(remaining, band_size)
        if take > 0:
            subtotal += take * rate
            breakdown.append({"units": take, "rate": rate})
        remaining -= take
        upper_bound = bound
        if remaining <= 0:
            break
    if remaining > 0:
        subtotal += remaining * TOP_RATE
        breakdown.append({"units": remaining, "rate": TOP_RATE})

    running_total = subtotal
    if tier == "vip":
        running_total -= running_total * Decimal("0.10")
    if coupon == "save5":
        running_total -= running_total * Decimal("0.05")

    final_price = running_total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    subtotal = subtotal.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    discount_total = (subtotal - final_price).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    return {
        "subtotal": subtotal,
        "discount_total": discount_total,
        "final_price": final_price,
        "breakdown": breakdown,
    }
