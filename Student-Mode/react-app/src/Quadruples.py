import pandas as pd

# Define the quadruple data structure
class Quadruple:
    def __init__(self, operator, operand1, operand2, result):
        self.operator = operator
        self.operand1 = operand1
        self.operand2 = operand2
        self.result = result

    def to_dict(self):
        return {
            "Operator": self.operator,
            "Operand1": self.operand1,
            "Operand2": self.operand2,
            "Result": self.result
        }

# Define the quadruple generator
class QuadrupleGenerator:
    def __init__(self):
        self.quadruples = []
        self.temp_count = 0

    def new_temp(self):
        temp_var = f"T{self.temp_count}"
        self.temp_count += 1
        return temp_var

    def generate_quadruple(self, operator, operand1, operand2):
        result = self.new_temp()
        quad = Quadruple(operator, operand1, operand2, result)
        self.quadruples.append(quad)
        return result

    def get_quadruples_as_dataframe(self):
        # Convert each quadruple to a dictionary and then to a DataFrame
        data = [quad.to_dict() for quad in self.quadruples]
        return pd.DataFrame(data)

# Function to generate the quadruples DataFrame from a list of operations
def generate_quadruples_dataframe(operations):
    generator = QuadrupleGenerator()
    # Generate quadruples for each operation
    for op, op1, op2 in operations:
        generator.generate_quadruple(op, op1, op2)
    # Return the generated quadruples as a DataFrame
    return generator.get_quadruples_as_dataframe()

# Define operations
operations = [
    ("+", "a", "b"),
    ("*", "T0", "c"),
    ("-", "T1", "d"),
    ("/", "T2", "e")
]

# Get the DataFrame output
y = generate_quadruples_dataframe(operations)
y
print(y)  