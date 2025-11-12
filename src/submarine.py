from src.submarine_interface import SubmarineInterface

from dataclasses import dataclass, replace
from typing import List


# --- Commands constants ---
class Commands:
    UP = "up"
    DOWN = "down"
    FORWARD = "forward"


# --- Command record ---
@dataclass(frozen=True)
class Command:
    text: str
    value: int

    @staticmethod
    def from_text(text: str) -> "Command":
        """Equivalent de FromText(this string text)"""
        parameters = text.split(" ")
        return Command(parameters[0], int(parameters[1]))

    @staticmethod
    def forward(value: int) -> "Command":
        return Command(Commands.FORWARD, value)

    @staticmethod
    def down(value: int) -> "Command":
        return Command(Commands.DOWN, value)

    @staticmethod
    def up(value: int) -> "Command":
        return Command(Commands.UP, value)


# --- Submarine record ---
class Submarine:
    aim: int = 0
    position: int = 0
    depth: int = 0

    def execute(self, command: Command) -> "Submarine":
        """Exécute une commande sur le sous-marin."""
        print(command)
        if command.text == Commands.UP:
            self.aim = self.aim - command.value
        elif command.text == Commands.DOWN:
            self.aim = self.aim + command.value
        elif command.text == Commands.FORWARD:
            self.position = self.position + command.value
            self.depth = self.depth + (command.value * self.aim)
        else:
            raise ValueError(f"Unknown command {command.text}")

    def execute_many(self, *commands: str) -> "Submarine":
        """Exécute plusieurs commandes textuelles successives."""
        submarine = self
        for cmd_text in commands:
            submarine.execute(Command.from_text(cmd_text))


# --- Exemple d'utilisation ---
if __name__ == "__main__":
    s = Submarine()
    result = s.execute_many("forward 5", "down 3", "up 1", "forward 2")
    print(result)