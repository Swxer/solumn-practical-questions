MIN_X = 1
MIN_N, MAX_N = 0, 10
MIN_T, MAX_T = 1, 100

class RangeError(ValueError):
  """Custom exception for out-of-range input."""
  pass

class InputError(ValueError):
  """Custom exception for input errors (e.g., wrong number of tokens)."""
  pass

def mystic_waves_solution():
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
  try:
    # Number of test cases
    t = int(input())

    if not (MIN_T <= t <= MAX_T):
        raise RangeError("Number of test cases must be between 1 and 100.")
    try:
      # For each test case, determine the total energy value
      for _ in range(t):

        # Input for x, n
        user_input = input()
        data = user_input.split()

        if len(data) != 2:
            raise InputError("Please provide exactly two integers.")
        
        x = int(data[0])
        n = int(data[1])

        if x < MIN_X:
            raise RangeError("x value must be at least 1.")
        if not (MIN_N <= n <= MAX_N):
            raise RangeError("n must between 0 and 10")

        # Even n results in 0 total energy, odd n results in x total energy
        total_energy = x if n % 2 != 0 else 0
        print(total_energy)

    except (RangeError, InputError) as e:
      print(f"Error: {e}")
    except ValueError:
      print("Error: Both values must be integers.")

  except RangeError as e:
    print(f"Error: {e}")
  except ValueError:
    print("Error: Number of test cases must be an integer.")

if __name__ == "__main__":
    mystic_waves_solution()