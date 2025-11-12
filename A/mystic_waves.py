def print_calculated_waves() -> None:
    """
    Reads the number of test cases (t) and then processes t lines of input,
    each containing the magical energy value (x) and the number of waves (n),
    with added input validation.

    Expected Input Format:
    t
    x1 n1
    x2 n2
    ...
    """

    # Number of test cases
    t = int(input())
    
    # For each test case, determine the total energy value
    for _ in range(t):
        # Input for x, n
        user_input = input()
        data = user_input.split()

        if len(data) != 2:
            raise ValueError("Please provide exactly two integers.")
        
        x = int(data[0])
        n = int(data[1])

        # Even n results in 0 total energy, odd n results in x total energy
        total_energy = x if n % 2 != 0 else 0
        print(total_energy)

if __name__ == "__main__":
    print_calculated_waves()