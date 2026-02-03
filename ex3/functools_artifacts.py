import operator
from functools import reduce, partial, lru_cache, singledispatch
from typing import Callable, Any


def spell_reducer(spells: list[int], operation: str) -> int:
    """
    Combine rule influences using different strategies.
    """
    operations: dict[str, Callable] = {
        "add": operator.add,
        "multiply": operator.mul,
        "max": max,
        "min": min,
    }

    if operation not in operations:
        raise ValueError(f"Unknown reduction operation: {operation}")

    return reduce(operations[operation], spells)


def apply_rule(
    rule: str,
    strength: int,
    target: str,
) -> str:
    return f"{rule} applied to {target} (strength {strength})"


def partial_enchanter(base_rule: Callable) -> dict[str, Callable]:
    """
    Create enchantments from primal elemental forces.
    """
    return {
        "fire_enchant": partial(base_rule, "Primal Flame", 50),
        "ice_enchant": partial(base_rule, "Silent Ice", 50),
        "lightning_enchant": partial(base_rule, "Living Storm", 50),
    }


@lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    """
    Cost grows recursively with power level.
    """
    if n <= 1:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable:
    """
    Dispatch rule effects based on input type.
    """

    @singledispatch
    def dispatch(value: Any) -> str:
        return f"Rule rejected: unsupported input {type(value)}"

    @dispatch.register(int)
    def _(power: int) -> str:
        return f"Raw power invoked ({power})"

    @dispatch.register(str)
    def _(statement: str) -> str:
        return f"Rule inscribed: '{statement}'"

    @dispatch.register(list)
    def _(rules: list[str]) -> str:
        return f"Multiple rules chained ({len(rules)})"

    return dispatch


class WizardAdvancedDemo:
    """Demonstrates advanced functional tools."""
    @staticmethod
    def _test_rule_reducer() -> None:
        print("Rule influence reducer:")
        values = [10, 20, 30, 40]
        print(" Add influence      →", spell_reducer(values, "add"))
        print(" Multiply influence →", spell_reducer(values, "multiply"))
        print(" Minimum influence  →", spell_reducer(values, "min"))
        print(" Maximum influence  →", spell_reducer(values, "max"), "\n")

    @staticmethod
    def _test_rule_variants() -> None:
        print("Rule variants (partial):")
        variants = partial_enchanter(apply_rule)
        print(" Fire       →", variants["fire_enchant"]("Mind"))
        print(" Ice        →", variants["ice_enchant"]("Action"))
        print(" Lightning  →", variants["lightning_enchant"]("Truth"), "\n")

    @staticmethod
    def _test_cost_of_power() -> None:
        print("Cost of power (memoized):")
        print(" Power level 10 →", memoized_fibonacci(10))
        print(" Power level 15 →", memoized_fibonacci(15), "\n")

    @staticmethod
    def _test_rule_dispatcher() -> None:
        print("Rule dispatcher:")
        dispatcher = spell_dispatcher()
        print(" Int input   →", dispatcher(42))
        print(" Str input   →", dispatcher("People believe what they want"))
        print(" List input  →", dispatcher(["belief", "choice", "knowledge"]))
        print()

    @staticmethod
    def run() -> None:
        WizardAdvancedDemo._test_rule_reducer()
        WizardAdvancedDemo._test_rule_variants()
        WizardAdvancedDemo._test_cost_of_power()
        WizardAdvancedDemo._test_rule_dispatcher()


def main() -> None:
    WizardAdvancedDemo.run()


if __name__ == "__main__":
    main()
