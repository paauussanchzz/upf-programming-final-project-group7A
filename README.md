# Airbnb Market Simulation & Real Data Analysis (Group 7A)

Final Project for **Programming (21960)** — Universitat Pompeu Fabra (UPF).

## Group Members

- **Pau Sánchez Llopis** (`paauussanchzz`)
- **Blanca Santos i Trias** (`blancasaa`)
- **Jana Saguer Amills** (`janasaguer01`)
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
conda activate final_project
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

- `reports/graph1.png`: Final wealth distribution by host's original area.
- `reports/graph2_v0.png`: Evolution of active hosts under the original bidding rule.
- `reports/graph2_v1.png`: Evolution of active hosts under the modified bidding rule.

## Part 2 — Real Data Analysis

The notebook compares Airbnb market concentration and median nightly prices in Barcelona and Madrid.

Hosts are classified into two categories:

- Single-listing hosts.
- Multi-listing hosts.

Listings with missing or invalid prices and prices above €1,000 are excluded. Market concentration results therefore refer to the filtered dataset.

### Data Sources

The analysis uses the following Inside Airbnb datasets (17 September 2026):

- [Barcelona listings](https://data.insideairbnb.com/spain/catalonia/barcelona/2026-09-17/data/listings.csv.gz)
- [Madrid listings](https://data.insideairbnb.com/spain/comunidad-de-madrid/madrid/2026-09-17/data/listings.csv.gz)

Download the datasets and save them in the `data/` directory using the following filenames:

- `data/barcelona_listings.csv.gz`
- `data/madrid_listings.csv.gz`

Uncompressed `.csv` files with the same base names are also supported.

The notebook uses the local datasets when available and automatically downloads any missing dataset.

### Running the Notebook

Activate the project environment and launch Jupyter Notebook from the root directory of the repository:

```bash
conda activate final_project
jupyter notebook
```

If running without Conda, install Jupyter using `pip install notebook` before launching it.

Open `notebooks/part2.ipynb` and run all cells.

The notebook can also be executed using Google Colab.

### Generated Figure

- `reports/graph3.png`: Comparison of market concentration and median nightly prices by room type in Barcelona and Madrid.

## Final Presentation

The final presentation is available at `reports/presentation.pdf`.

## Collaboration and Workflow

Our group followed a collaborative development approach similar to mob programming. All four members worked together during in-person sessions at the university library, using a single computer.

Throughout the project, all members participated in discussing implementation decisions, designing algorithms, solving programming problems, analysing data, interpreting results, and preparing the final presentation.

Rather than dividing the project into individual tasks, we developed both parts collectively.

Since we used Pau's computer and GitHub account to implement and upload our work, the commit history does not individually reflect each member's participation.
