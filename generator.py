
import random

def generate_test_case(test_id, R, C, min_val, max_val, output_dir="test_cases"):
    with open(f"{output_dir}/{test_id}.in", "w") as f_in:
        f_in.write(f"{R} {C}\n")
        for _ in range(R):
            f_in.write(" ".join(str(random.randint(min_val, max_val)) for _ in range(C)) + "\n")

def main():
    # Create test_cases directory if it doesn't exist
    import os
    if not os.path.exists("test_cases"):
        os.makedirs("test_cases")

    # Test Case 1: Small Grid, Normal Values (similar to example)
    generate_test_case(1, 3, 3, 1, 10)

    # Test Case 2: 1x1 Grid
    generate_test_case(2, 1, 1, 1, 100)

    # Test Case 3: 1xN Grid
    generate_test_case(3, 1, 5, 1, 100)

    # Test Case 4: Nx1 Grid
    generate_test_case(4, 5, 1, 1, 100)

    # Test Case 5: Larger Grid, Normal Values
    generate_test_case(5, 10, 10, 1, 1000)

    # Test Case 6: Larger Grid, High Values (to check for overflow issues if not using long long / large int)
    generate_test_case(6, 5, 5, 100000, 1000000)

    # Test Case 7: Grid with many small values, few large values (power usage critical)
    with open("test_cases/7.in", "w") as f_in:
        R, C = 4, 4
        f_in.write(f"{R} {C}\n")
        grid = [
            [1, 1, 1, 1],
            [1, 1000000, 1, 1],
            [1, 1, 1, 1],
            [1, 1, 1, 1]
        ]
        for row in grid:
            f_in.write(" ".join(map(str, row)) + "\n")

    # Test Case 8: Grid with values that make halving significant
    with open("test_cases/8.in", "w") as f_in:
        R, C = 3, 3
        f_in.write(f"{R} {C}\n")
        grid = [
            [10, 20, 30],
            [5, 100, 15],
            [1, 2, 3]
        ]
        for row in grid:
            f_in.write(" ".join(map(str, row)) + "\n")

    # Test Case 9: Max size grid, average values
    generate_test_case(9, 1000, 1000, 1, 100)

    # Test Case 10: Max size grid, max values
    generate_test_case(10, 1000, 1000, 1000000, 1000000)

if __name__ == "__main__":
    main()

