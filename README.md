# Macao Tourism Recovery and Economic Performance, 2000–2024

A CISC7204 Class F Team 03 project, presented by Zhao Wei. My documented responsibilities included importing and merging the source data and contributing to the data dictionary. The analysis and conclusions are team work.

## Research question

How closely did overnight tourist arrivals track real GDP per capita in Macao, and how far had each indicator recovered by 2024 relative to 2019?

## Data and usage

- **Overnight tourist trips:** [UN Tourism, distributed by Our World in Data](https://ourworldindata.org/grapher/international-tourist-trips). Each overnight trip counts as an arrival. The original provider’s [reuse terms](https://ourworldindata.org/faqs#can-i-reuse-or-republish-your-data) apply to third-party data. The repository links to the source rather than redistributing its extracts.
- **Real GDP per capita:** [World Bank World Development Indicators](https://data.worldbank.org/indicator/NY.GDP.PCAP.PP.KD?locations=MO), indicator `NY.GDP.PCAP.PP.KD`, in constant 2021 international dollars at purchasing power parity. See the [World Bank dataset terms](https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets).

The two series are joined by year. The study uses 25 annual observations from 2000 to 2024.

## Reproduce the analysis

From the repository root, with Python 3.10 or later and an internet connection for data retrieval:

```sh
python -m pip install -r requirements.txt
python prepare_data.py
python analysis.py
```

`prepare_data.py` writes the merged local CSV to `data/`. If you have access to the original course extracts, use `python prepare_data.py --extracts PATH_TO_EXTRACT_DIRECTORY` to use the exact input snapshot. The live providers may revise historical observations. `analysis.py` writes four charts to `visuals/` and summary statistics to `results/`.

## Methods and findings

The team used pandas to join and validate annual observations, SciPy to compare Pearson and Spearman correlations in levels and annual growth rates, and Matplotlib to show historical trends and recovery. In the original submission, Pearson’s *r* was 0.819 in full-sample levels. Within the pre-pandemic subset, it was 0.811 in levels and 0.559 in annual growth rates. In 2024, arrivals stood at 86.1% of their 2019 level and real GDP per capita stood at 83.7%.

![Comparison of correlations in levels and annual growth, with full-sample and pre-pandemic groups](fig4_correlation_comparison.png)

![Two bars show that 2024 arrivals reached 86.1% of 2019 and GDP per capita reached 83.7%](fig3_recovery_2024_vs_2019.png)

## Limitation

The sample contains a single economy and 25 annual observations. Common trends and pandemic shocks can contribute to the association. The descriptive analysis does not estimate the causal effect of tourism on GDP.
