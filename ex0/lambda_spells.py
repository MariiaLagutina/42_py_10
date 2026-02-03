from typing import TypedDict


class Artifact(TypedDict):
    name: str
    power: int


class Mage(TypedDict):
    name: str
    power: int
    element: str


def artifact_sorter(artifacts: list[Artifact]) -> list[Artifact]:
    return sorted(artifacts, key=lambda a: a["power"], reverse=True)


def power_filter(mages: list[Mage], min_power: int) -> list[Mage]:
    return list(filter(lambda m: m["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda s: f"* {s} *", spells))


def mage_stats(mages: list[Mage]) -> dict[str, float]:
    powers = list(map(lambda m: m["power"], mages))

    return {
        "max_power": max(powers),
        "min_power": min(powers),
        "avg_power": round(sum(powers) / len(powers), 2) if powers else 0.0,
    }


class ArtifactDemo:
    """Imperative shell for demonstrating FP functions."""
    @staticmethod
    def run() -> None:
        artifacts: list[Artifact] = [
            {"name": "Wizard's Fire", "power": 100},
            {"name": "Dragon Scale", "power": 85},
            {"name": "Sword of Truth", "power": 95},
        ]

        mages: list[Mage] = [
            {"name": "Seeker of Truth", "power": 120, "element": "will"},
            {"name": "Confessor", "power": 90, "element": "control"},
            {"name": "Sister of the Light", "power": 60, "element": "faith"},
        ]

        spells: list[str] = [
            "belief over truth",
            "choice has consequences",
            "knowledge is power",
        ]

        ArtifactDemo._print_artifacts(artifact_sorter(artifacts))
        ArtifactDemo._print_mages(power_filter(mages, 80))
        ArtifactDemo._print_spells(spell_transformer(spells))
        ArtifactDemo._print_stats(mage_stats(mages))

    @staticmethod
    def _print_artifacts(artifacts: list[Artifact]) -> None:
        print("Artifacts sorted by power:")
        print(
            " → ".join(
                f"{a['name']} ({a['power']} power)" for a in artifacts
            ),
            "\n",
        )

    @staticmethod
    def _print_mages(mages: list[Mage]) -> None:
        print("Mages with power >= 80:")
        for mage in mages:
            print(f"- {mage['name']} ({mage['power']}, {mage['element']})")
        print()

    @staticmethod
    def _print_spells(spells: list[str]) -> None:
        print("Transformed spells:")
        print(" ".join(spells), "\n")

    @staticmethod
    def _print_stats(stats: dict[str, float]) -> None:
        print("Mage power statistics:")
        print(f"Max power: {stats['max_power']}")
        print(f"Min power: {stats['min_power']}")
        print(f"Average power: {stats['avg_power']}")


def main() -> None:
    ArtifactDemo.run()


if __name__ == "__main__":
    main()
