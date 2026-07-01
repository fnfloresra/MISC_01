"""
main.py - Interactive driver for the iterative factorial algorithm
Matches the flowchart logic exactly while adding input validation & error handling.
"""

def factorial(n) -> int:
    """Calculate the factorial of a non-negative integer n."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("Input must be a non-negative integer")
    
    if n == 0 or n == 1:
        return 1
    
    result = 1
    i = 2
    while i <= n:
        result *= i
        i += 1
    return result


def main():
    print("🔢 Factorial Calculator")
    print("=" * 35)
    
    while True:
        user_input = input("\nEnter a non-negative integer (or 'q' to quit): ").strip()
        
        if user_input.lower() == 'q':
            print("✅ Exiting. Goodbye!")
            break
            
        try:
            n = int(user_input)
            
            if n < 0:
                raise ValueError("Input must be a non-negative integer")
                
            result = factorial(n)
            print(f"✅ {n}! = {result}")
            
        except ValueError as e:
            # Catches both int() conversion errors and custom ValueErrors
            print(f"❌ Invalid input: {e}")
        except Exception as e:
            print(f"⚠ Unexpected error: {e}")


if __name__ == "__main__":
    main()
