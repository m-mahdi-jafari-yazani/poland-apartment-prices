# Dataset

This document follows the data step by step, from the original file to the
dataset used in the project.

| Stage | File | Rows | Columns | Created by |
|---|---|---|---|---|
| [1. Raw dataset](#stage-1-raw-dataset) | `data/raw/apartments_pl_2024_06.csv` | 21,501 | 28 | `scripts/download_data.py` |
| [2. Project dataset](#stage-2-project-dataset) | `data/processed/apartments.csv` | 16,154 | 14 | `scripts/build_dataset.py` |

`python3 run.py` creates both files.

## Stage 1: Raw Dataset

Sale offers for apartments in the 15 largest cities in Poland, collected from
local listing websites in June 2024. Each row is one offer. This file is
downloaded from Kaggle and never edited.

| | |
|---|---|
| Source | [Apartment Prices in Poland](https://www.kaggle.com/datasets/krzysztofjamroz/apartment-prices-in-poland), version 9 |
| Author | Krzysztof Jamroz |
| License | Apache 2.0 |

### Raw Columns

Distances are in kilometres. Points of interest (POI) are schools, clinics, post
offices, kindergartens, restaurants, colleges, and pharmacies.

| Column | Description | Values | Missing |
|---|---|---|---|
| `id` | Offer identifier | unique text | 0% |
| `price` | Asking price in PLN | 191,000 to 3,000,000 | 0% |
| `city` | City name | 15 cities | 0% |
| `squareMeters` | Apartment area in m² | 25 to 150 | 0% |
| `rooms` | Number of rooms | 1 to 6 | 0% |
| `floor` | Floor of the apartment | 1 to 29 | 16.6% |
| `floorCount` | Number of floors in the building | 1 to 29 | 1.0% |
| `buildYear` | Construction year | 1850 to 2024 | 15.7% |
| `type` | Building type | `blockOfFlats`, `apartmentBuilding`, `tenement` | 20.5% |
| `buildingMaterial` | Building material | `brick`, `concreteSlab` | 40.9% |
| `condition` | Apartment condition | `premium`, `low` | 74.0% |
| `ownership` | Ownership type | `condominium`, `cooperative`, `udział` (share) | 0% |
| `hasParkingSpace` | Parking space | `yes`, `no` | 0% |
| `hasBalcony` | Balcony | `yes`, `no` | 0% |
| `hasElevator` | Elevator in the building | `yes`, `no` | 4.5% |
| `hasSecurity` | Security | `yes`, `no` | 0% |
| `hasStorageRoom` | Storage room | `yes`, `no` | 0% |
| `latitude`, `longitude` | Location | coordinates | 0% |
| `centreDistance` | Distance to the city centre | 0.02 to 16.48 | 0% |
| `poiCount` | Number of POIs within 500 m | 0 to 212 | 0% |
| `schoolDistance` | Distance to the nearest school | up to 4.92 | 0.1% |
| `clinicDistance` | Distance to the nearest clinic | up to 4.92 | 0.3% |
| `postOfficeDistance` | Distance to the nearest post office | up to 4.80 | 0.1% |
| `kindergartenDistance` | Distance to the nearest kindergarten | up to 4.77 | 0.1% |
| `restaurantDistance` | Distance to the nearest restaurant | up to 4.93 | 0.1% |
| `collegeDistance` | Distance to the nearest college | up to 5.00 | 2.7% |
| `pharmacyDistance` | Distance to the nearest pharmacy | up to 4.80 | 0.1% |

### Raw Cities

| City | Rows | Share |
|---|---|---|
| `warszawa` | 6,962 | 32.4% |
| `krakow` | 3,245 | 15.1% |
| `wroclaw` | 2,271 | 10.6% |
| `gdansk` | 1,986 | 9.2% |
| `lodz` | 1,691 | 7.9% |
| `bydgoszcz` | 937 | 4.4% |
| `gdynia` | 828 | 3.9% |
| `poznan` | 793 | 3.7% |
| `szczecin` | 647 | 3.0% |
| `katowice` | 593 | 2.8% |
| `lublin` | 574 | 2.7% |
| `czestochowa` | 385 | 1.8% |
| `bialystok` | 231 | 1.1% |
| `radom` | 195 | 0.9% |
| `rzeszow` | 163 | 0.8% |

### Things to Know

- Prices are asking prices, not final transaction prices.
- Missing values are stored as empty strings. In R, read the files with
  `na.strings = c("", "NA")`; otherwise missing text values are not detected.
- 207 rows repeat another row in every column except `id`.

## Stage 2: Project Dataset

A smaller version of the raw dataset, with fewer cities and only the columns
used in the project.

### What Changes

The steps are listed in order, with the size of the dataset after each one.

| Step | Change | Rows | Columns |
|---|---|---|---|
| 0 | Start from the raw dataset | 21,501 | 28 |
| 1 | Keep only the 5 most frequent cities | 16,155 | 28 |
| 2 | Remove the ownership type `udział` (1 row left), so `ownership` has two levels | 16,154 | 28 |
| 3 | Remove 14 columns | 16,154 | 14 |
| 4 | Renumber `id` from 1 and move `price` to the last column | 16,154 | 14 |

In total, **75.1%** of the raw rows remain. All other values are unchanged, and
missing values and repeated rows are kept.

### Why Columns Are Removed

| Removed columns | Reason |
|---|---|
| `type`, `condition` | Too many missing values |
| `buildingMaterial` | Too many missing values, and strongly related to `buildYear` |
| `latitude`, `longitude` | Location is described by `city` and `centreDistance` |
| `schoolDistance`, `clinicDistance`, `postOfficeDistance`, `kindergartenDistance`, `restaurantDistance`, `collegeDistance` | Weak relationship with price |
| `hasBalcony`, `hasSecurity`, `hasStorageRoom` | Little effect on price when other features are considered |

### Project Columns

| Column | Description | Values | Missing |
|---|---|---|---|
| `id` | Row number | 1 to 16,154 | 0% |
| `city` | City name | `warszawa`, `krakow`, `wroclaw`, `gdansk`, `lodz` | 0% |
| `squareMeters` | Area in m² | 25 to 150 | 0% |
| `rooms` | Number of rooms | 1 to 6 | 0% |
| `floor` | Floor of the apartment | 1 to 29 | 16.7% |
| `floorCount` | Number of floors in the building | 1 to 29 | 0.9% |
| `buildYear` | Construction year | 1850 to 2024 | 13.1% |
| `ownership` | Ownership type | `condominium`, `cooperative` | 0% |
| `centreDistance` | Distance to the city centre in km | 0.02 to 16.48 | 0% |
| `poiCount` | Number of points of interest within 500 m | 0 to 212 | 0% |
| `pharmacyDistance` | Distance to the nearest pharmacy in km | 0.001 to 3.011 | 0.1% |
| `hasParkingSpace` | Parking space | `no`, `yes` | 0% |
| `hasElevator` | Elevator in the building | `yes`, `no` | 4.1% |
| `price` | Asking price in PLN (target) | 191,000 to 3,000,000 | 0% |

### Project Cities

| City | Rows | Share |
|---|---|---|
| `warszawa` | 6,962 | 43.1% |
| `krakow` | 3,244 | 20.1% |
| `wroclaw` | 2,271 | 14.1% |
| `gdansk` | 1,986 | 12.3% |
| `lodz` | 1,691 | 10.5% |
