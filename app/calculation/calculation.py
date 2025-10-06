from app.operation.operations import Operation

class Calculation:
    def __init__(self, a, b, operation):
        self.a = a
        self.b = b
        self.operation = operation

    def perform(self):
        return self.operation(self.a, self.b)

class CalculationFactory:
    @staticmethod
    def create_calculation(a, b, operation_name):
        operations = {
            'add': Operation.add,
            'subtract': Operation.subtract,
            'multiply': Operation.multiply,
            'divide': Operation.divide
        }
        if operation_name not in operations:
            raise ValueError(f"Invalid operation: {operation_name}")
        return Calculation(a, b, operations[operation_name])
