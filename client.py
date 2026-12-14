from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import requests


API_URL = "http://127.0.0.1:8001/countries"
PROJECT_DIR = Path(__file__).resolve().parent


def main() -> None:
    response = requests.get(API_URL, timeout=20)
    response.raise_for_status()

    data_frame = pd.DataFrame(response.json())
    print(data_frame)

    csv_path = PROJECT_DIR / "exported_countries.csv"
    data_frame.to_csv(csv_path, index=False)
    print(f"\nExported {len(data_frame)} rows to {csv_path}")

    if data_frame.empty:
        print("No country data was available for plotting.")
        return

    figure, axis = plt.subplots(figsize=(10, 6))
    axis.scatter(data_frame["population"], data_frame["area"], alpha=0.7)
    axis.set_title("Country Population vs Area")
    axis.set_xlabel("Population")
    axis.set_ylabel("Area (sq. km)")
    axis.grid(True)

    plot_path = PROJECT_DIR / "population_vs_area.png"
    figure.tight_layout()
    figure.savefig(plot_path, dpi=150)
    plt.close(figure)
    print(f"Saved scatter plot to {plot_path}")


if __name__ == "__main__":
    main()
