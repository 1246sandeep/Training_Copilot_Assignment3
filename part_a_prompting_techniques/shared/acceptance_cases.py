"""Shared acceptance test data for all three Part A implementations.

Each implementation's own test file imports `ACCEPTANCE_CASES` and
`INVALID_CASES` from here and runs them against its local `calculate_price`.
This guarantees all three are judged against exactly the same bar.

Values were derived by hand from `shared/spec.md`:
    tiers: 1-9 @ $12, 10-49 @ $10, 50-199 @ $8, 200+ @ $6 (graduated)
    vip:    10% off subtotal
    SAVE5:  additional 5% off the post-VIP amount
"""
from decimal import Decimal

# (quantity, customer_tier, coupon_code) -> (subtotal, discount_total, final_price)
ACCEPTANCE_CASES: list[tuple[int, str, str | None, Decimal, Decimal, Decimal]] = [
    (1, "standard", None, Decimal("12.00"), Decimal("0.00"), Decimal("12.00")),
    (9, "standard", None, Decimal("108.00"), Decimal("0.00"), Decimal("108.00")),
    (10, "standard", None, Decimal("118.00"), Decimal("0.00"), Decimal("118.00")),
    (15, "standard", None, Decimal("168.00"), Decimal("0.00"), Decimal("168.00")),
    (49, "standard", None, Decimal("508.00"), Decimal("0.00"), Decimal("508.00")),
    (50, "standard", None, Decimal("516.00"), Decimal("0.00"), Decimal("516.00")),
    (199, "standard", None, Decimal("1708.00"), Decimal("0.00"), Decimal("1708.00")),
    (200, "standard", None, Decimal("1714.00"), Decimal("0.00"), Decimal("1714.00")),
    (1000, "standard", None, Decimal("6514.00"), Decimal("0.00"), Decimal("6514.00")),
    (15, "vip", None, Decimal("168.00"), Decimal("16.80"), Decimal("151.20")),
    (15, "standard", "SAVE5", Decimal("168.00"), Decimal("8.40"), Decimal("159.60")),
    (15, "vip", "SAVE5", Decimal("168.00"), Decimal("24.36"), Decimal("143.64")),
    (1, "VIP", None, Decimal("12.00"), Decimal("1.20"), Decimal("10.80")),
    (1, "standard", "save5", Decimal("12.00"), Decimal("0.60"), Decimal("11.40")),
]

# (quantity, customer_tier, coupon_code) that must raise ValueError
INVALID_CASES: list[tuple[object, str, str | None]] = [
    (0, "standard", None),
    (-5, "standard", None),
    (2.5, "standard", None),
    (15, "gold", None),
    (15, "standard", "BOGUS"),
]
