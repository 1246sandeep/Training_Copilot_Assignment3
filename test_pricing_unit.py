"""Unit tests for each individual tiered-pricing implementation."""

from __future__ import annotations

from decimal import Decimal
from importlib import import_module
from types import ModuleType
from typing import Any

import pytest
from acceptance_cases import ACCEPTANCE_CASES, INVALID_CASES


IMPLEMENTATIONS: tuple[ModuleType, ...] = (
    import_module("zero_shot_pricing"),
    import_module("few_shot_pricing"),
    import_module("cot_pricing"),
)

BOUNDARY_BREAKDOWNS: list[tuple[int, list[tuple[int, Decimal]]]] = [
    (9, [(9, Decimal("12.00"))]),
    (10, [(9, Decimal("12.00")), (1, Decimal("10.00"))]),
    (49, [(9, Decimal("12.00")), (40, Decimal("10.00"))]),
    (50, [(9, Decimal("12.00")), (40, Decimal("10.00")), (1, Decimal("8.00"))]),
    (199, [(9, Decimal("12.00")), (40, Decimal("10.00")), (150, Decimal("8.00"))]),
    (
        200,
        [
            (9, Decimal("12.00")),
            (40, Decimal("10.00")),
            (150, Decimal("8.00")),
            (1, Decimal("6.00")),
        ],
    ),
    (
        1000,
        [
            (9, Decimal("12.00")),
            (40, Decimal("10.00")),
            (150, Decimal("8.00")),
            (801, Decimal("6.00")),
        ],
    ),
]

ADDITIONAL_INVALID_CASES: list[tuple[Any, Any, Any, str]] = [
    (True, "standard", None, "quantity"),
    (None, "standard", None, "quantity"),
    ("2", "standard", None, "quantity"),
    (1, None, None, "customer_tier"),
    (1, 7, None, "customer_tier"),
    (1, "standard", 7, "coupon_code"),
    (1, "standard", "", "coupon_code"),
]


def result_field(result: Any, field_name: str) -> Any:
    """Read an output field from either the dict or dataclass result shape."""
    if isinstance(result, dict):
        return result[field_name]
    return getattr(result, field_name)


def breakdown_values(result: Any) -> list[tuple[int, Decimal]]:
    """Normalize breakdown entries from either implementation result shape."""
    breakdown = result_field(result, "breakdown")
    return [
        (line["units"], line["rate"])
        if isinstance(line, dict)
        else (line.units, line.rate)
        for line in breakdown
    ]


@pytest.mark.parametrize(
    "implementation",
    IMPLEMENTATIONS,
    ids=("zero-shot", "few-shot", "chain-of-thought"),
)
@pytest.mark.parametrize(
    "quantity,tier,coupon,expected_subtotal,expected_discount,expected_final",
    ACCEPTANCE_CASES,
)
def test_price_outputs_match_shared_acceptance_cases(
    implementation: ModuleType,
    quantity: int,
    tier: str,
    coupon: str | None,
    expected_subtotal: Decimal,
    expected_discount: Decimal,
    expected_final: Decimal,
) -> None:
    """Verify all public monetary results against the shared pricing examples."""
    result = implementation.calculate_price(quantity, tier, coupon)

    assert result_field(result, "subtotal") == expected_subtotal
    assert result_field(result, "discount_total") == expected_discount
    assert result_field(result, "final_price") == expected_final


@pytest.mark.parametrize(
    "implementation",
    IMPLEMENTATIONS,
    ids=("zero-shot", "few-shot", "chain-of-thought"),
)
@pytest.mark.parametrize("quantity,tier,coupon", INVALID_CASES)
def test_invalid_shared_inputs_raise_value_error(
    implementation: ModuleType,
    quantity: Any,
    tier: str,
    coupon: str | None,
) -> None:
    """Reject invalid inputs from the shared acceptance dataset."""
    with pytest.raises(ValueError):
        implementation.calculate_price(quantity, tier, coupon)


@pytest.mark.parametrize(
    "implementation",
    IMPLEMENTATIONS,
    ids=("zero-shot", "few-shot", "chain-of-thought"),
)
@pytest.mark.parametrize(
    "quantity,tier,coupon,invalid_field",
    ADDITIONAL_INVALID_CASES,
)
def test_invalid_input_types_name_the_invalid_field(
    implementation: ModuleType,
    quantity: Any,
    tier: Any,
    coupon: Any,
    invalid_field: str,
) -> None:
    """Reject invalid argument types with an error identifying the field."""
    with pytest.raises(ValueError, match=invalid_field):
        implementation.calculate_price(quantity, tier, coupon)


@pytest.mark.parametrize(
    "implementation",
    IMPLEMENTATIONS,
    ids=("zero-shot", "few-shot", "chain-of-thought"),
)
@pytest.mark.parametrize("quantity,expected_breakdown", BOUNDARY_BREAKDOWNS)
def test_tier_boundaries_have_exact_breakdown(
    implementation: ModuleType,
    quantity: int,
    expected_breakdown: list[tuple[int, Decimal]],
) -> None:
    """Verify graduated bands use the correct quantity and rate at boundaries."""
    result = implementation.calculate_price(quantity, "standard")
    breakdown = breakdown_values(result)

    assert breakdown == expected_breakdown
    assert sum(units for units, _ in breakdown) == quantity
    assert sum(
        (Decimal(units) * rate for units, rate in breakdown),
        start=Decimal("0.00"),
    ) == result_field(result, "subtotal")


@pytest.mark.parametrize(
    "implementation",
    IMPLEMENTATIONS,
    ids=("zero-shot", "few-shot", "chain-of-thought"),
)
def test_money_fields_are_decimal_and_breakdown_is_a_list(
    implementation: ModuleType,
) -> None:
    """Keep the result monetary types and breakdown collection consistent."""
    result = implementation.calculate_price(15, "standard")

    for field_name in ("subtotal", "discount_total", "final_price"):
        assert isinstance(result_field(result, field_name), Decimal)
    assert isinstance(result_field(result, "breakdown"), list)


def test_cot_validation_normalizes_tier_and_coupon() -> None:
    """Normalize case-insensitive values before applying pricing rules."""
    cot_module = import_module("cot_pricing")

    assert cot_module.validate_inputs(1, "VIP", "save5") == ("vip", "save5")


@pytest.mark.parametrize(
    "quantity,expected_subtotal,expected_units",
    [
        (9, Decimal("108.00"), [9]),
        (10, Decimal("118.00"), [9, 1]),
        (50, Decimal("516.00"), [9, 40, 1]),
        (200, Decimal("1714.00"), [9, 40, 150, 1]),
    ],
)
def test_cot_subtotal_helper_calculates_each_band(
    quantity: int,
    expected_subtotal: Decimal,
    expected_units: list[int],
) -> None:
    """Test the decomposed subtotal calculation at tier transitions."""
    cot_module = import_module("cot_pricing")

    subtotal, breakdown = cot_module.compute_graduated_subtotal(quantity)

    assert subtotal == expected_subtotal
    assert [line.units for line in breakdown] == expected_units


@pytest.mark.parametrize(
    "tier,coupon,expected",
    [
        ("standard", None, Decimal("168.00")),
        ("vip", None, Decimal("151.2000")),
        ("standard", "save5", Decimal("159.6000")),
        ("vip", "save5", Decimal("143.640000")),
    ],
)
def test_cot_discount_helper_covers_each_discount_branch(
    tier: str,
    coupon: str | None,
    expected: Decimal,
) -> None:
    """Verify standard, VIP, coupon, and stacked discount calculations."""
    cot_module = import_module("cot_pricing")

    assert cot_module.apply_discounts(Decimal("168.00"), tier, coupon) == expected


@pytest.mark.parametrize(
    "amount,expected",
    [
        (Decimal("1.004"), Decimal("1.00")),
        (Decimal("1.005"), Decimal("1.01")),
        (Decimal("-1.005"), Decimal("-1.01")),
    ],
)
def test_cot_rounding_helper_uses_half_up(
    amount: Decimal,
    expected: Decimal,
) -> None:
    """Round ties away from zero at the second decimal place."""
    cot_module = import_module("cot_pricing")

    assert cot_module.round_money(amount) == expected

