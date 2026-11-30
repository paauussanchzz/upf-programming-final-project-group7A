
# Airbnb Market Simulation & Real Data Analysis (Group 7A)

Final Project for **Programming (21960)** — Universitat Pompeu Fabra (UPF).

## Group Members

- **Pau Sánchez Llopis** (`paauussanchzz`)
- **Blanca Santos i Trias** (`blancasaa`)
- **Jana Saguer Amills**
- **Bru Raga Derid** (`bruraga`)

## Repository Structure

- `src/final_project/`: Core simulation classes (`place.py`, `host.py`, `city.py`).
- `main.py`: Entry point for running the simulation and generating the simulation figures.
- `notebooks/part2.ipynb`: Analysis of real Airbnb listings in Barcelona and Madrid.
- `data/`: Directory for Airbnb datasets.
- `reports/`: Generated figures and final presentation.
- `environment.yml`: Conda environment configuration.
- `pyproject.toml`: Project configuration and dependencies.

## Installation & Execution

### Using Conda

```bash
conda env create -f environment.yml
conda activate final-project
pip install -e .
python main.py
```

### Without Conda

```bash
pip install -e .
python main.py
```

Run these commands from the root directory of the repository.

## Part 1 — Market Simulation

The simulation models an Airbnb market with 100 properties over 180 months (15 years).

Two bidding strategies are compared:

- **v0 (Original rule):** Hosts bid all their available profits.
- **v1 (Modified rule):** Hosts bid the asking price plus 10% of the difference between their available profits and the asking price.

The simulations use a fixed random seed (42) for reproducibility.

### Generated Figures

- `graph1.png`: Final wealth distribution by host's original area.
- `graph2_v0.png`: Evolution of active hosts under the original bidding rule.
- `graph2_v1.png`: Evolution of active hosts under the modified bidding rule.

## Part 2 — Real Data Analysis

The notebook compares Airbnb market concentration and median nightly prices in Barcelona and Madrid.

Hosts are classified into two categories:

- Single-listing hosts.
- Multi-listing hosts.

Listings with missing or invalid prices and prices above €1,000 are excluded. Market concentration results therefore refer to the filtered dataset.

The notebook generates `graph3.png`.

### Data Sources

The notebook automatically downloads the following Inside Airbnb datasets (17 September 2026):

- [Barcelona listings](https://data.insideairbnb.com/spain/catalonia/barcelona/2026-09-17/data/listings.csv.gz)
- [Madrid listings](https://data.insideairbnb.com/spain/comunidad-de-madrid/madrid/2026-09-17/data/listings.csv.gz)

The notebook can also be executed using Google Colab.
