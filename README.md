# NumPy Demo

A small, self-contained script demonstrating common [NumPy](https://numpy.org/) operations: array creation, reshaping/indexing, math operations, statistics, and broadcasting.

## Requirements

- Python 3.8+
- NumPy

Install NumPy with:

```bash
pip install numpy
```

## Usage

Run the demo script:

```bash
python numpy_demo.py
```

## What it covers

| Section | Description |
|---|---|
| **Array Basics** | Creating arrays with `np.array`, `np.arange`, `np.linspace`; inspecting shape and dtype |
| **Reshaping & Indexing** | Reshaping a flat array into a matrix, slicing rows/columns, transposing |
| **Math Operations** | Element-wise addition/multiplication, dot product, exponentiation |
| **Statistics** | Mean, standard deviation, min/max, median on random data |
| **Broadcasting** | Adding a vector to every row of a matrix without explicit loops |

## Example Output

```
--- Array Basics ---
a: [1 2 3 4 5]
b (arange 0-10 step 2): [0 2 4 6 8]
c (linspace 0-1, 5 pts): [0.   0.25 0.5  0.75 1.  ]
shape of a: (5,) | dtype: int64

--- Math Operations ---
x + y: [5 7 9]
x * y: [ 4 10 18]
Dot product: 32
```

## License

Feel free to use, modify, and share this code for learning or reference purposes.
