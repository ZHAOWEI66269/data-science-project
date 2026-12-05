# Data Sources

## Primary analysis data

### Tourism arrivals

- Variable: International overnight tourist trips per year.
- Institutional source: UN Tourism.
- Distribution source: Our World in Data.
- OWID dataset slug: `international-tourist-trips`.
- URL: https://ourworldindata.org/grapher/international-tourist-trips
- Coverage used: 2000-2024.
- Definition: overnight tourist trips; repeat visits count; same-day visits are excluded.
- Location: Macao.

### Real GDP per capita

- Variable: GDP per capita, PPP, constant 2021 international dollars.
- Source: World Bank World Development Indicators.
- Indicator: `NY.GDP.PCAP.PP.KD`.
- Indicator page: https://data.worldbank.org/indicator/NY.GDP.PCAP.PP.KD?locations=MO
- API endpoint: https://api.worldbank.org/v2/country/MAC/indicator/NY.GDP.PCAP.PP.KD?format=json&per_page=100
- Coverage used: 2000-2024.
- Location: Macao.

## Why UN Tourism arrivals rather than World Bank arrivals

The World Bank arrivals indicator `ST.INT.ARVL` ended in 2020 for Macao in the supplied project materials and includes a broader definition of arrivals, including same-day visitors. The project therefore uses the UN Tourism overnight-tourist-trips series distributed by OWID. This gives a consistent definition and full coverage through 2024.

## Reproduction

The analysis reads a locally generated CSV. See [the README](../README.md) for the download and original-extract workflows and [the codebook](../CODEBOOK.md) for transformations.
