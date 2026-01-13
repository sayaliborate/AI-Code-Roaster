# Example of bad Python code with multiple issues
# This file demonstrates various code quality problems that CodeRoast AI can detect

def calculate_average(numbers):  # Too many parameters (but this one is okay)
    # Long function with multiple issues
    total = 0
    count = 0

    # Nested loops - bad practice
    for i in range(len(numbers)):
        for j in range(len(numbers)):
            if i == j:
                total += numbers[i]
                count += 1
                break

    # Unused variable
    unused_variable = "This is never used"

    # Deep nesting
    if total > 0:
        if count > 0:
            if len(numbers) > 0:
                average = total / count
                return average
            else:
                return 0
        else:
            return 0
    else:
        return 0

# Function with high complexity
def complex_function(x, y, z, a, b, c, d):  # Too many parameters
    result = 0

    # Multiple nested conditions
    if x > 0:
        if y > 0:
            if z > 0:
                if a > 0:
                    if b > 0:
                        if c > 0:
                            if d > 0:
                                result = x + y + z + a + b + c + d
                            else:
                                result = x + y + z + a + b + c
                        else:
                            result = x + y + z + a + b
                    else:
                        result = x + y + z + a
                else:
                    result = x + y + z
            else:
                result = x + y
        else:
            result = x
    else:
        result = 0

    return result

# Another long function
def another_long_function():
    # This function is intentionally long to demonstrate the issue
    lines = []
    for i in range(100):  # This will make the function long
        line = f"This is line number {i}"
        lines.append(line)

        # Some unnecessary nesting
        if i % 2 == 0:
            if i % 4 == 0:
                if i % 8 == 0:
                    lines.append(f"Special line: {i}")
                else:
                    lines.append(f"Even line: {i}")
            else:
                lines.append(f"Odd line: {i}")
        else:
            lines.append(f"Regular line: {i}")

    return lines

# Main execution
if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5]
    avg = calculate_average(nums)
    print(f"Average: {avg}")

    result = complex_function(1, 2, 3, 4, 5, 6, 7)
    print(f"Complex result: {result}")

    lines = another_long_function()
    print(f"Generated {len(lines)} lines")
