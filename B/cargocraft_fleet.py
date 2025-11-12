def print_min_max_propulsion():
    """
    This function reads the number of test cases (t), and for each case, reads the
    total number of propulsion units (n). It then calculates the minimum and
    maximum total number of crafts (a + b) that adds up to n.

    Expected Input Format:
    t
    n1
    n2
    ...
    """

    t = int(input())

    # For each test case, determine the total energy value
    for i in range(t):
        n = int(input())

        result = calculate_min_max_crafts(n)
        min_crafts, max_crafts = result

        if min_crafts == -1 or max_crafts == -1:
            print("-1")
        else:
            print(f"{min_crafts} {max_crafts}")


def calculate_min_max_crafts(n: int) -> tuple[int, int]:
    """
    Calculate the minimum and maximum number of crafts that can make up a total
    of n propulsion units, using only Type A and Type B crafts.
    """
    PROPULSION_A = 4
    PROPULSION_B = 6

    min_crafts = calculate_propulsion(n, PROPULSION_B, PROPULSION_A)
    max_crafts = calculate_propulsion(n, PROPULSION_A, PROPULSION_B)

    return (min_crafts, max_crafts)


def calculate_propulsion(n: int, main: int, leftover: int) -> int:
    # The sum of propulsion A and propulsion B never results in an odd number.
    if n % 2 != 0:
        return -1

    # Find the highest value that leaves a valid remainder.
    count_main = n // main

    remaining_units = 0

    while count_main >= 0:
        remaining_units = n - main * count_main

        solution_found = remaining_units % leftover == 0
        if solution_found:
            break

        count_main -= 1

    # If count_main drops below zero without finding a solution, it's impossible.
    if count_main < 0:
        return -1

    count_leftover = remaining_units // leftover

    return count_leftover + count_main


if __name__ == "__main__":
    print_min_max_propulsion()
