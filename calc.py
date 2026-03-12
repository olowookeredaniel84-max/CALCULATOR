
def add(x: float, y: float) -> float:
    """Add two numbers."""
    return x + y


def subtract(x: float, y: float) -> float:
    """Subtract y from x."""
    return x - y


def multiply(x: float, y: float) -> float:
    """Multiply two numbers."""
    return x * y


def divide(x: float, y: float) -> float:
    """Divide x by y. Raises ZeroDivisionError if y is zero."""
    if y == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return x / y


def calculate(expression: str) -> float:
    """
    Parse expression like "5 + 3", "10 × 2", "7 − 4", or "8 ÷ 2".
    Supports both keyboard symbols (+ - * /) and fancy symbols (× ÷ −).
    Returns the result as float.
    """

    parts = [p.strip() for p in expression.split() if p.strip()]
    
    if len(parts) != 3:
        raise ValueError("Invalid format. Use: number operator number (example: 10 + 5)")

    try:
        num1 = float(parts[0])
        op_raw = parts[1]
        num2 = float(parts[2])
    except ValueError:
        raise ValueError("Invalid number(s). Please enter valid numbers only.")

    op = op_raw.replace('−', '-').replace('×', '*').replace('÷', '/').strip()

    if op == '+':
        return add(num1, num2)
    elif op == '-':
        return subtract(num1, num2)
    elif op == '*':
        return multiply(num1, num2)
    elif op == '/':
        return divide(num1, num2)
    else:
        raise ValueError(f"Invalid operator '{op_raw}'. Supported: +, −, ×, ÷ (or -, *, /)")



def clear_screen() -> None:
    """Clear the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')



def main() -> None:
    print("🚀 Simple Command-Line Calculator")
    print("Supported operations: +  −  ×  ÷  (and 'clear')")
    print("Examples:  25 + 17    or    100 × 2    or    50 ÷ 4")
    print("Type 'clear' to clear screen | Type 'exit' or 'quit' to stop\n")

    while True:
        user_input = input("Enter calculation or command: ").strip()

        # Handle exit
        if user_input.lower() in ['exit', 'quit']:
            print("👋 Goodbye!")
            break

        # Handle clear
        elif user_input.lower() == 'clear':
            clear_screen()
            print("🧹 Screen cleared!\n")
            continue

        else:
            try:
                result = calculate(user_input)
                
                # Nice output: show integer if possible
                if result.is_integer():
                    print(f"✅ Result: {int(result)}")
                else:
                    print(f"✅ Result: {result}")
                
            except ZeroDivisionError:
                print("❌ Error: Cannot divide by zero!")
            except ValueError as e:
                print(f"❌ Input error: {e}")
            except Exception as e:
                print(f"❌ Unexpected error: {e}")
            
            print() 


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")