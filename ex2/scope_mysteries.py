from typing import Callable


def mage_counter() -> Callable[[], int]:
    """
    Counts how many times magic was used.
    Closure keeps track of usage count.
    """
    count: int = 0

    def increase() -> int:
        nonlocal count
        count += 1
        return count

    return increase


def spell_accumulator(initial_power: int) -> Callable[[int], int]:
    """
    Accumulates the cost of magic over time.
    """
    power: int = initial_power

    def accumulate(amount: int = 10) -> int:
        nonlocal power
        power += amount
        return power

    return accumulate


def enchantment_factory(enchantment_type: str) -> Callable[[str], str]:
    """
    Creates enchantments based on wizard rules.
    """
    def enchant(target: str) -> str:
        return f"{enchantment_type} {target}"

    return enchant


def memory_vault() -> dict[str, Callable]:
    """
    Stores and recalls consequences of choices.
    """
    memory: dict[str, object] = {}

    def store(key: str, value: object) -> None:
        memory[key] = value

    def recall(key: str) -> object:
        return memory.get(key, "Memory not found")

    return {
        "store": store,
        "recall": recall,
    }


class WizardClosuresDemo:
    """Demonstrates closures and stored state."""
    @staticmethod
    def _test_mage_counter() -> None:
        print("Testing mage counter:")
        counter = mage_counter()
        print(" First rule invocation  → total uses:", counter())
        print(" Second rule invocation → total uses:", counter())
        print(" Third rule invocation  → total uses:", counter(), "\n")

    @staticmethod
    def _test_spell_accumulator() -> None:
        print("Testing spell accumulator:")
        accumulator = spell_accumulator(50)
        print(" Minor spell cast → total cost:", accumulator())
        print(" Minor spell cast → total cost:", accumulator())
        print(" Major spell cast → total cost:", accumulator(25), "\n")

    @staticmethod
    def _test_enchantment_factory() -> None:
        print("Testing enchantment factory:")
        belief = enchantment_factory("Belief shapes truth")
        print(" Enchantment applied →", belief("Perception dominates"))
        print(" Enchantment applied →", belief("Truth bends"), "\n")

    @staticmethod
    def _test_memory_vault() -> None:
        print("Testing memory vault:")
        vault = memory_vault()
        store = vault["store"]
        recall = vault["recall"]

        store("choice_1", "Power gained at a cost")
        store("choice_2", "Knowledge without wisdom")

        print(" Recalling consequence of choice_1 →", recall("choice_1"))
        print(" Recalling consequence of choice_2 →", recall("choice_2"))
        print(" Recalling unknown choice →", recall("choice_3"), "\n")

    @staticmethod
    def run() -> None:
        WizardClosuresDemo._test_mage_counter()
        WizardClosuresDemo._test_spell_accumulator()
        WizardClosuresDemo._test_enchantment_factory()
        WizardClosuresDemo._test_memory_vault()


def main() -> None:
    WizardClosuresDemo.run()


if __name__ == "__main__":
    main()
