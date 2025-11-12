# Question B: Cargo Craft Fleet

This folder contains the Python solution for the Cargo Craft Fleet challenge, which determines the minimum and maximum total number of crafts required to achieve a total propulsion unit target `n`, where crafts have propulsion values of 4 and 6

## File

- `cargocraft_fleet.py`

## Prerequisites

Python 3.8+

## Execution

The script is designed to handle multiple test cases, reading the number of tests `T` first, followed by the payload targets `n`.

### Option A: Interactive Input

Run the script and enter the test cases manually when prompted:

```
python3 cargocraft_fleet.py
```

### Example Input Sequence:

```
2        # T: Number of test cases
10       # N: Payload Target 10
20       # N: Payload Target 20
```

### Option B: Input File Redirection (Recommended for Testing)

Create a text file (e.g., `input.txt`) containing your test cases and pipe it into the script:

```
python3 cargocraft_fleet.py < input_b.txt
```

Content of `input.txt`:

```
4
12
18
24
2
```
