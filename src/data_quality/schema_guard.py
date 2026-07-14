"""
Data quality — schema compatibility guard for warehouse / feature tables.

Main entry: assert_schema_compatible()
"""

from __future__ import annotations

from dataclasses import dataclass, field


# Simple widening rules for demo purposes
_COMPATIBLE_WIDEN = {
    ("int", "bigint"),
    ("float", "double"),
    ("string", "string"),
}


@dataclass
class SchemaVerdict:
    compatible: bool
    breaking_changes: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


def assert_schema_compatible(
    *,
    expected: dict[str, str],
    actual: dict[str, str],
    allow_additive: bool = True,
) -> SchemaVerdict:
    """
    Main method: ensure actual schema does not break consumers of expected schema.
    - Missing columns => breaking
    - Type changes outside widen set => breaking
    - New columns => warning (allowed if allow_additive)
    """
    breaking: list[str] = []
    warnings: list[str] = []

    for col, exp_type in expected.items():
        if col not in actual:
            breaking.append(f"missing_column:{col}")
            continue
        act_type = actual[col].lower()
        exp_l = exp_type.lower()
        if act_type != exp_l and (exp_l, act_type) not in _COMPATIBLE_WIDEN:
            breaking.append(f"type_change:{col}:{exp_l}->{act_type}")

    for col in actual:
        if col not in expected:
            msg = f"additive_column:{col}"
            if allow_additive:
                warnings.append(msg)
            else:
                breaking.append(msg)

    return SchemaVerdict(
        compatible=len(breaking) == 0,
        breaking_changes=breaking,
        warnings=warnings,
    )
