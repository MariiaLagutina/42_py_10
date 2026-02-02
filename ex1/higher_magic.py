from typing import Callable, List, Tuple


Spell = Callable[[str], str]


def spell_combiner(spell1: Spell, spell2: Spell
                   ) -> Callable[[str], Tuple[str, str]]:
    """
    Apply two spells to the same input and return both results.
    """
    return lambda text: (spell1(text), spell2(text))


def power_amplifier(base_spell: Spell, multiplier: int) -> Spell:
    """
    Magic of increase:
    enhances the spell result conceptually.
    """
    def amplified(text: str) -> str:
        result = base_spell(text)
        return f"{result} | amplified x{multiplier}"

    return amplified


def conditional_caster(condition: Callable[[str], bool], spell: Spell
                       ) -> Spell:
    """
    Apply spell only if condition is met.
    """
    return lambda text: spell(text) if condition(text) else "resisted"


def spell_sequence(spells: List[Spell]) -> Callable[[str], List[str]]:
    """
    Apply all spells to the same input and collect results.
    """
    return lambda text: [spell(text) for spell in spells]


def rule_belief(text: str) -> str:
    return f"{text} | belief shapes truth"


def rule_choice(text: str) -> str:
    return f"{text} | choice accepted"


def rule_knowledge(text: str) -> str:
    return f"{text} | knowledge applied"


def has_will(statement: str) -> bool:
    return "will" in statement.lower()


class HigherMagicDemo:
    def run(self) -> None:
        statement = "Power follows will"

        print("Original:")
        print(statement)
        print()

        print("spell_combiner:")
        combined = spell_combiner(rule_belief, rule_knowledge)
        print(combined(statement))
        print()

        print("spell_sequence:")
        sequence = spell_sequence(
            [rule_belief, rule_choice, rule_knowledge]
        )
        print(sequence(statement))
        print()

        print("power_amplifier:")
        amplified = power_amplifier(rule_knowledge, 2)
        print(amplified(statement))
        print()

        print("conditional_caster:")
        caster = conditional_caster(has_will, rule_belief)
        print(caster("Power follows desire"))
        print(caster("Power follows will"))


def main() -> None:
    HigherMagicDemo().run()


if __name__ == "__main__":
    main()
