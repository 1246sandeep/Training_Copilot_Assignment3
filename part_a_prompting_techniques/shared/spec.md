# Spec: Tiered (graduated) pricing calculator

All three implementations (zero-shot, few-shot, chain-of-thought) must satisfy
this spec exactly and pass `shared/acceptance_cases.py` unmodified.

## Function signature

```python
def calculate_price(quantity: int, customer_tier: str, coupon_code: str | None = None) -> PriceResult
```

`PriceResult` exposes (attribute or key): `subtotal`, `discount_total`,
`final_price`, `breakdown` (list of per-tier-band line items).

## Pricing tiers (graduated — like a tax bracket, NOT "whole order at one price")

| Units in this band | Price per unit |
|---|---|
| 1–9 | $12.00 |
| 10–49 | $10.00 |
| 50–199 | $8.00 |
| 200+ | $6.00 |

Example: `quantity=15` → units 1-9 at $12 (9 × $12 = $108) + units 10-15 at $10
(6 × $10 = $60) → subtotal = $168.00.

## Discounts (applied to the subtotal, in this order)

1. `customer_tier == "vip"` → 10% off subtotal.
2. `coupon_code == "SAVE5"` → additional flat 5% off the amount remaining
   after the VIP discount. Any other non-`None` coupon code is invalid.

## Validation

- `quantity` must be a positive integer (`quantity >= 1`). Otherwise raise
  `ValueError`.
- `customer_tier` must be `"standard"` or `"vip"` (case-insensitive). Otherwise
  raise `ValueError`.
- `coupon_code` must be `None` or `"SAVE5"` (case-insensitive). Otherwise raise
  `ValueError`.

## Rounding

All monetary output is a `Decimal` rounded to 2 places with `ROUND_HALF_UP`.

## Required edge cases

- Exact tier boundaries: 9, 10, 49, 50, 199, 200 units.
- Very large quantity (e.g. 1000).
- `quantity <= 0` and non-integer quantity → `ValueError`.
- Invalid `customer_tier` → `ValueError`.
- Invalid `coupon_code` → `ValueError`.
- VIP + valid coupon stacking together.
- Standard tier, no coupon (plain case).
