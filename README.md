# Drone Collision Prevention — Closest Pair Algorithms

This repository contains the code and report for **AI1225: Algorithms and Data Structures — Individual Assignment 1**. The project studies algorithms for detecting drones that are closest to each other in 2D and 3D space, including static and dynamic variants.

## Project Overview

The goal is to process drone location data and identify pairs of drones that are spatially close. The project compares baseline brute-force algorithms with more efficient approaches and evaluates their performance using execution-time tables and plots.

The work is organized into four main tasks:

1. **Task 1 — Closest Pair in 2D**
   - Finds the closest pair of drones in 2D space.
   - Compares a brute-force baseline with an optimized divide-and-conquer approach.

2. **Task 2 — Closest Pair in 3D**
   - Extends the closest-pair problem to 3D space.
   - Compares a brute-force baseline with an optimized 3D closest-pair approach.

3. **Task 3 — Top-k Closest Pairs in 3D**
   - Finds the top `k` closest drone pairs in 3D.
   - Uses pruning and heap-based tracking to avoid storing all possible pairs unnecessarily.

4. **Task 4 — Dynamic Top-k Closest Pairs**
   - Implements a proof-of-concept dynamic tracker for drone locations that change over time.
   - Updates results incrementally instead of recomputing everything from scratch.

## Repository Structure

```text
.
├── generating_files.py      # Script for generating synthetic 2D and 3D drone datasets
├── task1.ipynb              # Task 1: closest pair in 2D
├── task2.ipynb              # Task 2: closest pair in 3D
├── task3.ipynb              # Task 3: top-k closest pairs in 3D
├── task4.ipynb              # Task 4: dynamic top-k closest pairs in 3D
├── report.pdf               # Assignment report
├── plots/
│   ├── task1.png            # Task 1 performance plot
│   ├── task2.png            # Task 2 performance plot
│   └── task3.png            # Task 3 performance plot
└── README.md
```

## Requirements

The notebooks use Python and the following standard/scientific libraries:

- Python 3.10+
- `matplotlib`
- Jupyter Notebook or JupyterLab

Most other imports are from the Python standard library, including:

- `csv`
- `math`
- `time`
- `heapq`
- `random`
- `collections`
- `pathlib`

Install the main dependency with:

```bash
pip install matplotlib notebook
```

## Dataset Generation

Synthetic drone datasets can be generated using:

```bash
python generating_files.py
```

By default, this script generates CSV files under a `data/` directory for both 2D and 3D cases.

Example generated files include:

```text
data/drones_2d_1000.csv
data/drones_2d_10000.csv
data/drones_3d_1000.csv
data/drones_3d_10000.csv
```

Large datasets, especially files with millions of rows, may take significant time and disk space to generate.

## How to Run

1. Clone the repository:

```bash
git clone <repository-url>
cd <repository-folder>
```

2. Install dependencies:

```bash
pip install matplotlib notebook
```

3. Generate datasets:

```bash
python generating_files.py
```

4. Open the notebooks:

```bash
jupyter notebook
```

5. Run the notebooks in order:

```text
task1.ipynb
task2.ipynb
task3.ipynb
task4.ipynb
```

## Algorithms Used

### Brute Force

The baseline approach compares every pair of drones and records the closest pair. This is simple and exact, but it has quadratic time complexity.

### Divide and Conquer

Tasks 1 and 2 use optimized closest-pair strategies that sort points and recursively divide the search space. This reduces the number of unnecessary pairwise comparisons.

### Heap-Based Top-k Tracking

Task 3 maintains the best `k` pairs using a heap. This helps track the closest pairs without keeping every pair in memory.

### Dynamic Incremental Updates

Task 4 uses a grid-based tracker to update drone positions and recompute only affected nearby pairs. This is useful for real-world monitoring systems where drone locations change over time.

## Outputs

The repository includes performance plots in the `plots/` folder:

- `plots/task1.png`
- `plots/task2.png`
- `plots/task3.png`

The full written analysis, complexity discussion, correctness arguments, tables, and observations are included in `report.pdf`.

## Notes

- The notebooks are intended for educational and experimental use.
- Runtime depends heavily on dataset size and machine specifications.
- Very large brute-force experiments may be skipped or limited because quadratic algorithms can become impractical.

## Author

Prepared for AI1225 — Algorithms and Data Structures.
