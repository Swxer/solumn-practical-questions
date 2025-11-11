MIN_T, MAX_T = 1, 1000
MIN_N, MAX_N = 1, 10**18

class RangeError(ValueError):
  """Custom exception for out-of-range input."""
  pass


def cargocraft_fleet_solution():
  try:
    t = int(input())

    if not (MIN_T <= t <= MAX_T):
      raise RangeError("Number of test cases must be between 1 and 100.")
    
    try:
      # For each test case, determine the total energy value
      for i in range(t):
        
        # main implementation
        pass

    except (RangeError) as e:
      print(f"Error: {e}")
    except ValueError:
      print("Error: Some errors")
    
  except RangeError as e:
    print(f"Error: {e}")
  except ValueError:
    print("Error: Number of test cases must be an integer.")

if __name__ == '__main__':
  cargocraft_fleet_solution()