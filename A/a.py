MIN_X = 1
MAX_N = 10
MIN_T, MAX_T = 1, 100

class RangeError(Exception):
  pass

class InputError(Exception):
  pass

def solution():
  try:
    num_test = int(input('Enter number of test cases: '))

    if not (MIN_T <= num_test <= MAX_T):
        raise RangeError("Number of test cases must be between 1 and 100.")

    try:
      for i in range(num_test):
        user_input = input("Enter a magical energy value (x) and a number of energy waves (n), separated by a space: ")
        data = user_input.split()

        if len(data) != 2:
            raise InputError("Please provide exactly two integers.")
        
        x = int(data[0])
        n = int(data[1])

        if x < MIN_X:
            raise RangeError("Magical energy value (x) must be at least 1.")
        if not (0 <= n <= MAX_N):
            raise RangeError("Number of energy waves (n) must be between 0 and 10.")

        # Even n results in 0 total energy, odd n results in x total energy
        total_energy = x if n % 2 != 0 else 0
        print(total_energy)
      
    except ValueError:
      print("Error: Both values must be integers.")
    except RangeError as e:
      print(f"Range Error: {e}")
    except InputError as e:
      print(f"Input Error: {e}")

  except ValueError:
    print("Error: Number of test cases must be an integer.")
  except RangeError as e:
    print(f"Range Error: {e}")

if __name__ == "__main__":
    solution()