import time
MIN_T, MAX_T = 1, 1000
MIN_N, MAX_N = 1, 10**18
PROPULSION_A = 4
PROPULSION_B = 6

class RangeError(ValueError):
  """Custom exception for out-of-range input."""
  pass

class InputError(ValueError):
  """Custom exception for input errors (e.g., wrong number of tokens)."""
  pass

def calculate_propulsion(n, main, leftover):
  b = n // main
  while b >= 0 and (n - main * b) % leftover != 0:
    b -= 1
  if b < 0:
    return -1
  a = (n - main * b) // leftover
  return a + b

def calculate_min_max_crafts(n):
  """
  Calculate the minimum and maximum number of crafts that can make up a total
  of n propulsion units, using only Type A and Type B crafts.
  """
  if n % 2 != 0:
    return -1

  # Find minimum by using many 6's as possible 
  min_crafts = calculate_propulsion(n, PROPULSION_B, PROPULSION_A)

  # Find maximum by using many 4's as possible 
  max_crafts = calculate_propulsion(n,PROPULSION_A, PROPULSION_B)

  return min_crafts, max_crafts


def cargocraft_fleet_solution():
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
  try:
    t = int(input())

    if not (MIN_T <= t <= MAX_T):
      raise RangeError("Number of test cases must be between 1 and 100.")
    
    try:
      # For each test case, determine the total energy value
      for i in range(t):
        # start_time = time.time()
        n = int(input())

        if not (MIN_N <= n <= MAX_N):
          raise RangeError("n must between 1 and 10^18")
        
        result = calculate_min_max_crafts(n)

        # end_time = time.time() # End timer
        # duration = (end_time - start_time) * 1000 # Convert to milliseconds

        if result == -1:
          print('-1')
        else:
          min_crafts, max_crafts = result
          print(f'{min_crafts} {max_crafts}')

        # print(f"Case {i+1} (N={n}) processed in {duration:.4f} ms")


    except (RangeError) as e:
      print(f"Error: {e}")
    except ValueError:
      print("Error: Please enter one integer value")
    
  except RangeError as e:
    print(f"Error: {e}")
  except ValueError:
    print("Error: Number of test cases must be an integer.")

if __name__ == '__main__':
  cargocraft_fleet_solution()