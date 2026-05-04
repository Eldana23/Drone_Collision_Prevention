import csv
import random
from pathlib import Path

def generate_drones_csv(
    out_path: str,
    n: int, # number of drones/rows
    dims: int = 2, #dimension
    width: float = 10_000.0, #map size
    seed: int = 42,
    batch_flush: int = 200_000
):

    if dims not in (2, 3):
        raise ValueError("dims must be 2 or 3")

    rng = random.Random(seed)
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    header = ["id", "x", "y"] if dims == 2 else ["id", "x", "y", "z"]

    with out_path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)

        for i in range(1, n + 1):
            if dims == 2:
                row = [i, rng.random() * width, rng.random() * width]
            else:
                row = [i, rng.random() * width, rng.random() * width, rng.random() * width]

            w.writerow(row)

            # Periodically flush to reduce data loss if interrupted
            if batch_flush and (i % batch_flush == 0):
                f.flush()

    print(f"Wrote {n:,} drones to {out_path} (dims={dims})")

if __name__ == "__main__":
    generate_drones_csv("data/drones_2d_1000.csv", n=1_000, dims=2, width=10_000)
    generate_drones_csv("data/drones_2d_10000.csv", n=10_000, dims=2, width=10_000)
    generate_drones_csv("data/drones_2d_100000.csv", n=100_000, dims=2, width=10_000)
    generate_drones_csv("data/drones_2d_1000000.csv", n=1_000_000, dims=2, width=10_000)
    generate_drones_csv("data/drones_2d_10000000.csv", n=10_000_000, dims=2, width=10_000)


    generate_drones_csv("data/drones_3d_1000.csv", n=1_000, dims=3, width=10_000)
    generate_drones_csv("data/drones_3d_10000.csv", n=10_000, dims=3, width=10_000)
    generate_drones_csv("data/drones_3d_100000.csv", n=100_000, dims=3, width=10_000)
    generate_drones_csv("data/drones_3d_1000000.csv", n=1_000_000, dims=3, width=10_000)
    generate_drones_csv("data/drones_3d_10000000.csv", n=10_000_000, dims=3, width=10_000)