"""Distinguer une constante de classe et une liste par instance."""

from dataclasses import dataclass, field
from typing import ClassVar


@dataclass
class Adherent:
    nom: str
    emprunts: list[str] = field(default_factory=list)
    QUOTA: ClassVar[int] = 2


def main():
    alice, bob = Adherent("Alice"), Adherent("Bob")
    alice.emprunts.append("Dune")
    print("Quota commun :", Adherent.QUOTA)
    print("Alice :", alice.emprunts)
    print("Bob :", bob.emprunts)
    print("Même liste :", alice.emprunts is bob.emprunts)
    assert alice.QUOTA == bob.QUOTA == 2
    assert alice.emprunts == ["Dune"] and not bob.emprunts


if __name__ == "__main__":
    main()
