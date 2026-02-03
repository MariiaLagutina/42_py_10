import time
import random
import functools
from typing import Any, Callable


def spell_timer(func: Callable) -> Callable:
    """
    Measures execution time of a rule.
    """

    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        print(f"Casting {func.__name__}...")
        start = time.perf_counter()
        result = func(*args, **kwargs)
        duration = time.perf_counter() - start
        print(f"Spell completed in {duration:.4f} seconds")
        return result

    return wrapper


def power_validator(min_power: int) -> Callable:
    """
    Validates that enough power is provided.
    """

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            power = kwargs.get("power")

            if power is None:
                for arg in args:
                    if isinstance(arg, (int, float)):
                        power = arg
                        break

            if power is None or power < min_power:
                return "Insufficient power for this spell"

            return func(*args, **kwargs)

        return wrapper

    return decorator


def retry_spell(max_attempts: int) -> Callable:
    """
    Retries spell execution on failure.
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt < max_attempts:
                        print(
                            f"Spell failed, retrying... "
                            f"(attempt {attempt}/{max_attempts})"
                        )

            return f"Spell casting failed after {max_attempts} attempts"

        return wrapper

    return decorator


@power_validator(min_power=10)
def apply_rule(statement: str = "Truth bends", power: int = 0) -> str:
    return f"Rule applied to '{statement}' with power {power}"


@retry_spell(max_attempts=3)
def trial_of_chance() -> None:
    if random.random() < 0.6:
        raise ValueError("Chance rejected the rule")
    print("Chance accepted the rule")


@spell_timer
def heavy_reasoning() -> int:
    total = 0
    for i in range(1_000_000):
        total += i
    return total


class MageGuild:
    """
    Demonstrates decorators on class methods.
    """

    @staticmethod
    def validate_mage_name(name: str) -> bool:
        return name.replace(" ", "").isalpha() and len(name) >= 3

    @power_validator(min_power=10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with power {power}"


class WizardDecoratorsDemo:
    @staticmethod
    def run() -> None:
        print("Timing decorator:")
        heavy_reasoning()
        print()

        print("Power validation:")
        print(apply_rule(power=12))
        print(apply_rule(power=5))
        print(apply_rule(), "\n")

        print("Retry decorator:")
        trial_of_chance()
        print()

        print("Class decorators:")
        council = MageGuild()
        print(" Name valid:", council.validate_mage_name("Dark Wizard"))
        print(" Name valid:", council.validate_mage_name("X7"))
        print(council.cast_spell("Belief shapes truth", 20))


def main() -> None:
    WizardDecoratorsDemo.run()


if __name__ == "__main__":
    main()
