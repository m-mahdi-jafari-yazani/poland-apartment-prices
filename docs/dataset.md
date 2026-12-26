# Dataset

## Original Dataset

Sale offers for apartments in the 15 largest cities in Poland, collected from
local listing websites in June 2024. Each row is one offer.

| | |
|---|---|
| Source | [Apartment Prices in Poland](https://www.kaggle.com/datasets/krzysztofjamroz/apartment-prices-in-poland), version 9 |
| Author | Krzysztof Jamroz |
| License | Apache 2.0 |
| File | `apartments_pl_2024_06.csv` |
| Size | 21,501 rows, 28 columns |

### Columns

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

### Notes

- Prices are asking prices, not final transaction prices.
- Missing values are stored as empty strings. In R, read the file with
  `na.strings = c("", "NA")`; otherwise missing text values are not detected.
- 207 rows repeat another row in every column except `id`.
- `ownership` has only 3 rows with the value `udział`.
- Cities are not equally represented: `warszawa` has 6,962 rows and `rzeszow`
  has 163.

## Project Dataset

`scripts/build_dataset.py` builds `data/processed/apartments.csv` from the
original file. It has 16,154 rows and 14 columns:

`id`, `city`, `squareMeters`, `rooms`, `floor`, `floorCount`, `buildYear`,
`ownership`, `centreDistance`, `poiCount`, `pharmacyDistance`,
`hasParkingSpace`, `hasElevator`, `price`

### Changes

- `id` is replaced with a sequence starting from 1.
- `price` is moved to the last column.
- Only the 5 most frequent cities are kept.
- Rows with the ownership type `udział` are removed, so `ownership` has two
  levels. Only 1 such row was left in these cities.
- 14 columns are removed:

| Removed columns | Reason |
|---|---|
| `type`, `condition` | Too many missing values |
| `buildingMaterial` | Too many missing values, and strongly related to `buildYear` |
| `latitude`, `longitude` | Location is described by `city` and `centreDistance` |
| `schoolDistance`, `clinicDistance`, `postOfficeDistance`, `kindergartenDistance`, `restaurantDistance`, `collegeDistance` | Weak relationship with price |
| `hasBalcony`, `hasSecurity`, `hasStorageRoom` | Little effect on price when other features are considered |

All other values are unchanged. Missing values and repeated rows are kept.

### Cities

After filtering, **75.1%** of the original rows remain (16,154 of 21,501).

| City | Original rows | Project rows | Share of project rows |
|---|---|---|---|
| `warszawa` | 6,962 | 6,962 | 43.1% |
| `krakow` | 3,245 | 3,244 | 20.1% |
| `wroclaw` | 2,271 | 2,271 | 14.1% |
| `gdansk` | 1,986 | 1,986 | 12.3% |
| `lodz` | 1,691 | 1,691 | 10.5% |
| `bydgoszcz` | 937 | removed | |
| `gdynia` | 828 | removed | |
| `poznan` | 793 | removed | |
| `szczecin` | 647 | removed | |
| `katowice` | 593 | removed | |
| `lublin` | 574 | removed | |
| `czestochowa` | 385 | removed | |
| `bialystok` | 231 | removed | |
| `radom` | 195 | removed | |
| `rzeszow` | 163 | removed | |
| **Total** | **21,501** | **16,154** | **100%** |
