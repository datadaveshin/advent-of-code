from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

input_file = BASE_DIR / "input.txt"

class Gate:
    def __init__(self, specification):
        self.specification = specification
        self.gate = {}

    @staticmethod
    def numerical_str_to_int(token):
        if token.isdigit():
            token = int(token)
        return token

    def parse_specification(self):
        tokens = self.specification.split()
        if "NOT" in self.specification:
            self.gate = {"operator": "NOT", "input": self.numerical_str_to_int(tokens[1]), "output": None, "completed": False}
            if self.gate["input"] == "b":
                self.gate["input"] = 46065
        elif "AND" in self.specification:
            self.gate = {"operator": "AND", "inputA": self.numerical_str_to_int(tokens[0]), "inputB": self.numerical_str_to_int(tokens[2]), "output": None, "completed": False}
            if self.gate["inputA"] == "b":
                self.gate["inputA"] = 46065
            if self.gate["inputB"] == "b":
                self.gate["inputB"] = 46065
        elif "OR" in self.specification:
            self.gate = {"operator": "OR", "inputA": self.numerical_str_to_int(tokens[0]), "inputB": self.numerical_str_to_int(tokens[2]), "output": None, "completed": False}
            if self.gate["inputA"] == "b":
                self.gate["inputA"] = 46065
            if self.gate["inputB"] == "b":
                self.gate["inputB"] = 46065
        elif "SHIFT" in self.specification:
            self.gate = {"operator": tokens[1], "inputA": self.numerical_str_to_int(tokens[0]), "inputB": self.numerical_str_to_int(tokens[2]), "output": None, "completed": False}
            if self.gate["inputA"] == "b":
                self.gate["inputA"] = 46065
            if self.gate["inputB"] == "b":
                self.gate["inputB"] = 46065
        else:
            self.gate = {"operator": "DIRECT", "input": self.numerical_str_to_int(tokens[0]), "output": None, "completed": False}
            if self.gate["input"] == "b":
                self.gate["input"] = 46065


class Circuit:
    def __init__(self, input_file):
        self.input_file = input_file
        self.specifications = self.read_contents()
        self.num_expected = len(self.specifications)
        self.num_completed = 0
        self.gates = {}

    def __str__(self):
        ret_str = "Specifications:\n"
        for spec in self.specifications:
            ret_str += f"{spec}\n"
        ret_str += "\nGates:\n"
        for name, gate in self.gates.items():
            ret_str += f"{name}: {gate}\n"
        return ret_str

    def read_contents(self):
        """Read contents"""
        with open(self.input_file) as f:
          lines = f.readlines()
          return [line.strip() for line in lines]

    def print_gate(self, name):
        print(f"{name}: {self.gates[name]}")

    def print_uncompleted(self):
        for gate in self.gates.values():
            if not gate["completed"]:
                print("uncompleted:", gate)

    def run(self):
        while self.num_completed < self.num_expected:
            for gate in self.gates.values():
                if not gate["completed"]:
                    match gate["operator"]:
                        case "AND":
                            self.evaluate_and(gate)
                        case "OR":
                            self.evaluate_or(gate)
                        case "NOT":
                            self.evaluate_not(gate)
                        case "LSHIFT":
                            self.evaluate_lshift(gate)
                        case "RSHIFT":
                            self.evaluate_rshift(gate)
                        case "DIRECT":
                            self.evaluate_direct(gate)
                        case _:
                            print("Unknown operation")

    def evaluate_direct(self, gate):
        if isinstance(gate["input"], int):
            gate["output"] = gate["input"]
            gate["completed"] = True
            self.num_completed += 1
        elif self.gates[gate["input"]]["completed"]:
            gate["output"] = self.gates[gate["input"]]["output"]
            gate["completed"] = True
            self.num_completed += 1

    def evaluate_not(self, gate):
        if isinstance(gate["input"], int):
            gate["output"] = ~gate["input"] & 0xFFFF
            gate["completed"] = True
            self.num_completed += 1
        elif self.gates[gate["input"]]["completed"]:
            gate["output"] = ~self.gates[gate["input"]]["output"] & 0xFFFF
            gate["completed"] = True
            self.num_completed += 1

    def evaluate_and(self, gate):
        if isinstance(gate["inputA"], str) and self.gates[gate["inputA"]]["completed"]:
            gate["inputA"] = self.gates[gate["inputA"]]["output"]
        if isinstance(gate["inputB"], str) and self.gates[gate["inputB"]]["completed"]:
            gate["inputB"] = self.gates[gate["inputB"]]["output"]
        if isinstance(gate["inputA"], int) and isinstance(gate["inputB"], int):
            gate["output"] = gate["inputA"] & gate["inputB"]
            gate["completed"] = True
            self.num_completed += 1

    def evaluate_or(self, gate):
        if isinstance(gate["inputA"], str) and self.gates[gate["inputA"]]["completed"]:
            gate["inputA"] = self.gates[gate["inputA"]]["output"]
        if isinstance(gate["inputB"], str) and self.gates[gate["inputB"]]["completed"]:
            gate["inputB"] = self.gates[gate["inputB"]]["output"]
        if isinstance(gate["inputA"], int) and isinstance(gate["inputB"], int):
            gate["output"] = gate["inputA"] | gate["inputB"]
            gate["completed"] = True
            self.num_completed += 1

    def evaluate_lshift(self, gate):
        if isinstance(gate["inputA"], str) and self.gates[gate["inputA"]]["completed"]:
            gate["inputA"] = self.gates[gate["inputA"]]["output"]
        if isinstance(gate["inputB"], str) and self.gates[gate["inputB"]]["completed"]:
            gate["inputB"] = self.gates[gate["inputB"]]["output"]
        if isinstance(gate["inputA"], int) and isinstance(gate["inputB"], int):
            gate["output"] = (gate["inputA"] << gate["inputB"]) & 0xFFFF
            gate["completed"] = True
            self.num_completed += 1

    def evaluate_rshift(self, gate):
        if isinstance(gate["inputA"], str) and self.gates[gate["inputA"]]["completed"]:
            gate["inputA"] = self.gates[gate["inputA"]]["output"]
        if isinstance(gate["inputB"], str) and self.gates[gate["inputB"]]["completed"]:
            gate["inputB"] = self.gates[gate["inputB"]]["output"]
        if isinstance(gate["inputA"], int) and isinstance(gate["inputB"], int):
            gate["output"] = (gate["inputA"] >> gate["inputB"])
            gate["completed"] = True
            self.num_completed += 1


def main():
    """Main function to test the test suites ability to test the module."""

    print("Running day07/solution_a.py main()")

    circuit = Circuit(input_file)

    for specification in circuit.specifications:
        gate = Gate(specification)
        gate.parse_specification()

        name = specification.split()[-1]
        circuit.gates[name] = gate.gate

    circuit.run()
    circuit.print_gate("a")

if __name__ == "__main__":
    main()
