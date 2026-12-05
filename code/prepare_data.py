"""Build the local analysis table from the original providers or local extracts."""

import argparse
import json
from pathlib import Path
from urllib.request import urlopen

import pandas as pd

from analysis import DATA_PATH, validate_data


OWID = "https://ourworldindata.org/grapher/international-tourist-trips.csv?tab=chart"
WORLD_BANK = "https://api.worldbank.org/v2/country/MAC/indicator/NY.GDP.PCAP.PP.KD?format=json&per_page=100"


def read_provider_data():
    trips = pd.read_csv(OWID)
    metric, = [column for column in trips if column not in {"Entity", "Code", "Year"}]
    macao = trips.loc[trips["Entity"].isin(["Macao", "Macau", "Macao SAR, China"]), ["Year", metric]]
    arrivals = macao.rename(columns={"Year": "year", metric: "arrivals"})
    with urlopen(WORLD_BANK, timeout=30) as response:
        _, observations = json.load(response)
    gdp = pd.DataFrame(observations)[["date", "value"]]
    return arrivals, gdp.rename(columns={"date": "year", "value": "gdp_pc"})


def prepare(arrivals, gdp):
    arrivals = arrivals.assign(year=arrivals["year"].astype(int))
    gdp = gdp.assign(year=gdp["year"].astype(int))
    annual = arrivals.merge(gdp, on="year", validate="one_to_one")
    annual = annual.loc[annual["year"].between(2000, 2024)].sort_values("year").copy()
    annual["period"] = pd.cut(
        annual["year"], [1999, 2019, 2022, 2024],
        labels=["Pre-pandemic (2000-2019)", "Pandemic (2020-2022)", "Recovery (2023-2024)"],
    )
    for source, prefix in [("arrivals", "arrivals"), ("gdp_pc", "gdp")]:
        values = annual[source]
        annual[f"{prefix}_index"] = (values / values.iloc[0]) * 100
        annual[f"{prefix}_yoy"] = values.pct_change(fill_method=None) * 100
    validate_data(annual)
    return annual


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extracts", type=Path, help="Directory of the two original course CSV extracts")
    args = parser.parse_args()
    if args.extracts:
        arrivals = pd.read_csv(args.extracts / "arrivals_un_tourism_owid_2000_2024.csv")
        gdp = pd.read_csv(args.extracts / "gdp_per_capita_world_bank_2000_2024.csv")
    else:
        arrivals, gdp = read_provider_data()
    data = prepare(arrivals, gdp)
    DATA_PATH.parent.mkdir(exist_ok=True)
    data.to_csv(DATA_PATH, index=False)
    print(f"Wrote {len(data)} observations to {DATA_PATH}")


if __name__ == "__main__":
    main()
