# Question A: Mystic Waves

This folder contains the Python solution for the Mystic Waves challenge, which calculates the final magical energy based on the initial energy value x and the number of waves n.

## File

- `mystic_waves.py`

## Prerequisites

Python 3.8+

## Execution

The script is designed to handle multiple test cases, reading the number of tests `t` first, followed by the `x`, `n` pairs.

### Option A: Interactive Input

Run the script and enter the test cases manually when prompted:

```
python3 mystic_waves.py
```

### Example Input Sequence:

```
2      # T: Number of test cases
5 3    # x:5, n:3 (Odd -> Result 5)
10 4   # x:10, n:4 (Even -> Result 0)
```

### Option B: Input File Redirection (Recommended for Testing)

Create a text file (e.g., `input.txt`) containing your test cases and pipe it into the script:

```
python3 mystic_waves.py < input.txt
```

Content of `input.txt`:

```
3
1 1
10 2
7 5
```
