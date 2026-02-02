from typing import Dict, List, TypedDict


class Artifact(TypedDict):
    name: str
    power: int


class Mage(TypedDict):
    name: str
    power: int
    element: str


def artifact_sorter(artifacts: List[Artifact]) -> List[Artifact]:
    return sorted(artifacts, key=lambda a: a["power"], reverse=True)


def power_filter(mages: List[Mage], min_power: int) -> List[Mage]:
    return list(filter(lambda m: m["power"] >= min_power, mages))


def spell_transformer(spells: List[str]) -> List[str]:
    return list(map(lambda s: f"* {s} *", spells))


def mage_stats(mages: List[Mage]) -> Dict[str, float]:
    powers = list(map(lambda m: m["power"], mages))

    return {
        "max_power": max(powers),
        "min_power": min(powers),
        "avg_power": round(sum(powers) / len(powers), 2) if powers else 0.0,
    }


class ArtifactDemo:
    """Imperative shell for demonstrating FP functions."""

    def run(self) -> None:
        artifacts: List[Artifact] = [
            {"name": "Wizard's Fire", "power": 100},
            {"name": "Dragon Scale", "power": 85},
            {"name": "Sword of Truth", "power": 95},
        ]

        mages: List[Mage] = [
            {"name": "Seeker of Truth", "power": 120, "element": "will"},
            {"name": "Confessor", "power": 90, "element": "control"},
            {"name": "Sister of the Light", "power": 60, "element": "faith"},
        ]

        spells: List[str] = [
            "belief over truth",
            "choice has consequences",
            "knowledge is power",
        ]

        self._print_artifacts(artifact_sorter(artifacts))
        self._print_mages(power_filter(mages, 80))
        self._print_spells(spell_transformer(spells))
        self._print_stats(mage_stats(mages))

    def _print_artifacts(self, artifacts: List[Artifact]) -> None:
        print("Artifacts sorted by power:")
        print(
            " → ".join(
                f"{a['name']} ({a['power']} power)" for a in artifacts
            ),
            "\n",
        )

    def _print_mages(self, mages: List[Mage]) -> None:
        print("Mages with power >= 80:")
        for mage in mages:
            print(f"- {mage['name']} ({mage['power']}, {mage['element']})")
        print()

    def _print_spells(self, spells: List[str]) -> None:
        print("Transformed spells:")
        print(" ".join(spells), "\n")

    def _print_stats(self, stats: Dict[str, float]) -> None:
        print("Mage power statistics:")
        print(f"Max power: {stats['max_power']}")
        print(f"Min power: {stats['min_power']}")
        print(f"Average power: {stats['avg_power']}")


def main() -> None:
    ArtifactDemo().run()


if __name__ == "__main__":
    main()
