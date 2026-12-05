# Macao Tourism Recovery and Economic Performance, 2000–2024

A CISC7204 Class F Team 03 project, presented by Zhao Wei. My documented responsibilities included importing and merging the source data and contributing to the data dictionary. The analysis and conclusions are team work.

## Research question

How closely did overnight tourist arrivals track real GDP per capita in Macao, and how far had each indicator recovered by 2024 relative to 2019?

## Data and usage

- **Overnight tourist trips:** [UN Tourism, distributed by Our World in Data](https://ourworldindata.org/grapher/international-tourist-trips). Each overnight trip counts as an arrival. The original provider’s [reuse terms](https://ourworldindata.org/faqs#can-i-reuse-or-republish-your-data) apply to third-party data. The repository links to the source rather than redistributing its extracts.
- **Real GDP per capita:** [World Bank World Development Indicators](https://data.worldbank.org/indicator/NY.GDP.PCAP.PP.KD?locations=MO), indicator `NY.GDP.PCAP.PP.KD`, in constant 2021 international dollars at purchasing power parity. See the [World Bank dataset terms](https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets).

I helped import and merge the two series on calendar year and document the variables in a data dictionary. `prepare_data.py` enforces a one-to-one join, which rejects duplicate years. The merged dataset is then checked for 25 unique years covering 2000–2024 and for a nonmissing value for each measure in every year.

See the [data source notes](data/DATA_SOURCES.md) for indicator definitions.

## Reproduce the analysis

Install dependencies from the repository root with Python 3.10 or later:

```sh
python -m pip install -r requirements.txt
```

### Reproduce the original coursework

Use the directory containing `arrivals_un_tourism_owid_2000_2024.csv` and `gdp_per_capita_world_bank_2000_2024.csv` from the course archive. This is the route used to verify the results reported below.

```sh
python code/prepare_data.py --extracts "PATH_TO_EXTRACT_DIRECTORY"
python code/analysis.py
```

### Rerun with current provider data

With an internet connection, fetch the current releases from the links documented above. Providers may revise historical observations, so a current-data run can differ from the coursework results.

```sh
python code/prepare_data.py
python code/analysis.py
```

Both routes write the merged CSV to `data/`. The analysis writes four charts to `visuals/` and summary statistics to `results/`.

For the interactive walkthrough, install Jupyter Notebook (`python -m pip install notebook`), prepare the data with either route above, then open [analysis notebook](notebooks/CISC7204_Team03_Macao_Tourism_GDP_Analysis.ipynb) and run its cells. The original coursework outputs are also available as the [correlation table](results/analysis_summary.csv), [correlation estimates](results/correlation_results.json), and [summary statistics](results/summary_stats.json). See the [codebook](CODEBOOK.md) for units and transformations.

## Methods and findings

The team used pandas to join and validate annual observations, SciPy to compare Pearson and Spearman correlations in levels and annual growth rates, and Matplotlib to show historical trends and recovery.

### Association before the pandemic

Tourist arrivals and real GDP per capita moved together more closely in levels than in their yearly changes. Pearson's *r* was 0.811 for pre-pandemic annual levels (2000–2019) and 0.559 for pre-pandemic year-over-year growth rates (2001–2019). Across the full 2000–2024 sample, the levels correlation was 0.819.

![Comparison of correlations in levels and annual growth, with full-sample and pre-pandemic groups](visuals/fig4_correlation_comparison.png)

[View the annual growth chart](visuals/fig2_yoy_growth.png).

### Recovery in 2024 compared with 2019

In 2024, arrivals stood at 86.1% of their own 2019 level and real GDP per capita stood at 83.7% of its own 2019 level. The two recovery rates differed by 2.4 percentage points.

![Two bars show that 2024 arrivals reached 86.1% of 2019 and GDP per capita reached 83.7%](visuals/fig3_recovery_2024_vs_2019.png)

## Limitation

The sample contains a single economy and 25 annual observations. Common trends and pandemic shocks can contribute to the association. The descriptive analysis does not estimate the causal effect of tourism on GDP.
