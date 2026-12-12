"""
Shared validation operations.

This module provides validation functions for data integrity and type checking.
"""


def validate_enum(el: str, el_name: str, expected_enum) -> str:
    allowed = {
        getattr(expected_enum, attr) for attr in vars(expected_enum) if attr.isupper()
    }

    if el not in allowed:
        raise ValueError(
            f"Invalid {el_name} '{el}'. Input should be: {sorted(allowed)}."
        )

    return el


def validate_type(el, el_name: str, expected_type: type | list[type]):
    if type(expected_type) is not type and type(expected_type) is not list:
        raise TypeError(
            f"Invalid expected_type type '{expected_type}'. Input should be: ['type', 'list[type]']."
        )

    if type(expected_type) is list:
        if not any(isinstance(el, t) for t in expected_type):
            allowed = ", ".join(t.__name__ for t in expected_type)
            raise TypeError(
                f"Invalid {el_name} type '{type(el).__name__}'. Input should be: [{allowed}]."
            )
        return el
    else:
        if not isinstance(el, expected_type):  # type: ignore
            raise TypeError(
                f"Invalid {el_name} type '{type(el).__name__}'. Input should be: '{expected_type.__name__}'."
            )

    return el
