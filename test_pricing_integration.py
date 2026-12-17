"""Integration tests comparing all pricing strategies against one another."""

from __future__ import annotations

from decimal import Decimal
from importlib import import_module
from types import ModuleType
from typing import Any

import pytest
from acceptance_cases import ACCEPTANCE_CASES


IMPLEMENTATIONS: tuple[ModuleType, ...] = (
    import_module("zero_shot_pricing"),
    import_module("few_shot_pricing"),
    import_module("cot_pricing"),
)


def result_field(result: Any, field_name: str) -> Any:
    """Read an output field from either the dict or dataclass result shape."""
    if isinstance(result, dict):
        return result[field_name]
    return getattr(result, field_name)


def normalized_output(result: Any) -> tuple[Any, ...]:
    """Convert each implementation result into one comparable output shape."""
    raw_breakdown = result_field(result, "breakdown")
    breakdown = tuple(
        (line["units"], line["rate"])
        if isinstance(line, dict)
        else (line.units, line.rate)
        for line in raw_breakdown
    )
    return (
        result_field(result, "subtotal"),
        result_field(result, "discount_total"),
        result_field(result, "final_price"),
        breakdown,
    )


@pytest.mark.parametrize(
    "quantity,tier,coupon,expected_subtotal,expected_discount,expected_final",
    ACCEPTANCE_CASES,
)
def test_all_strategies_pass_acceptance_cases_and_agree(
    quantity: int,
    tier: str,
    coupon: str | None,
    expected_subtotal: Decimal,
    expected_discount: Decimal,
    expected_final: Decimal,
) -> None:
    """Exercise all implementations through the same public pricing contract."""
    outputs = [
        normalized_output(module.calculate_price(quantity, tier, coupon))
        for module in IMPLEMENTATIONS
    ]

    assert len(set(outputs)) == 1
    assert outputs[0][:3] == (
        expected_subtotal,
        expected_discount,
        expected_final,
    )


@pytest.mark.parametrize(
    "implementation",
    IMPLEMENTATIONS,
    ids=("zero-shot", "few-shot", "chain-of-thought"),
)
@pytest.mark.parametrize("quantity", [1, 9, 10, 49, 50, 199, 200, 201, 1000])
@pytest.mark.parametrize(
    "tier,coupon",
    [
        ("standard", None),
        ("vip", None),
        ("standard", "SAVE5"),
        ("vip", "SAVE5"),
    ],
)
def test_public_contract_preserves_quantity_and_discount_invariants(
    implementation: ModuleType,
    quantity: int,
    tier: str,
    coupon: str | None,
) -> None:
    """Check quantity conservation and discount accounting end to end."""
    result = implementation.calculate_price(quantity, tier, coupon)
    subtotal = result_field(result, "subtotal")
    discount_total = result_field(result, "discount_total")
    final_price = result_field(result, "final_price")
    breakdown = normalized_output(result)[3]

    assert sum(units for units, _ in breakdown) == quantity
    assert sum(
        (Decimal(units) * rate for units, rate in breakdown),
        start=Decimal("0.00"),
    ) == subtotal
    assert subtotal - discount_total == final_price

