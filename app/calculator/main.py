from app.calculation.calculation import CalculationFactory

class CalculatorApp:
    def __init__(self):
        self.history = []

    def repl(self):
        print("Welcome to the Python Calculator!")
        print("Available commands: add, subtract, multiply, divide, history, help, exit")

        while True:
            user_input = input("\nEnter command: ").strip().lower()

            if user_input == 'exit':
                print("Goodbye!")
                break
            elif user_input == 'help':
                print("Use: [operation] num1 num2 (e.g., add 5 3)")
                continue
            elif user_input == 'history':
                for calc, result in self.history:
                    print(f"{calc} = {result}")
                continue

            parts = user_input.split()
            if len(parts) != 3:
                print("Invalid format. Try again (e.g., add 5 3).")
                continue

            op_name, num1_str, num2_str = parts

            if not num1_str.replace('.', '', 1).isdigit() or not num2_str.replace('.', '', 1).isdigit():
                print("Invalid numbers. Please enter numeric values.")
                continue

            try:
                num1, num2 = float(num1_str), float(num2_str)
                calc = CalculationFactory.create_calculation(num1, num2, op_name)
                result = calc.perform()
                self.history.append((user_input, result))
                print(f"Result: {result}")
            except ZeroDivisionError as e:
                print(f"Error: {e}")
            except ValueError as e:
                print(f"Error: {e}")
            except Exception:
                print("Unexpected error occurred.")  # pragma: no cover

if __name__ == "__main__":
    CalculatorApp().repl()
