# OLX Sniper

This project checks used offers on OLX and compares them with prices from Ceneo.

The script opens both websites in Selenium, collects product names and prices from OLX, searches the same products on Ceneo, and then compares the prices. If the OLX price is much lower, it prints the product and the OLX offer link.

I made this project to save time when checking used deals by hand.

## What it does

- Opens OLX and Ceneo in separate Chrome windows.
- Collects product names, prices, and links from OLX.
- Searches those products on Ceneo.
- Reads visible prices from Ceneo.
- Compares OLX and Ceneo prices.
- Prints offers that look much cheaper on OLX.

## How it works

1. Open OLX with the used filter enabled.
2. Extract products from the current OLX page.
3. Print the results in the console.
4. Search every product name on Ceneo.
5. Extract prices from Ceneo.
6. Compare prices.
7. If the price difference is big enough, print the OLX link.
8. Move to the next OLX page and repeat.

## Files

```text
olx_sniper/
├── Ceneo_tracker.py
├── main.py
├── sniper.py
├── requirements.txt
├── .gitignore
└── README.md
```

- `main.py` starts the program.
- `sniper.py` contains the main Selenium logic.
- `Ceneo_tracker.py` contains the Ceneo URL and selectors.

## Requirements

- Python 3.10+
- Google Chrome
- Internet connection

## Installation

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python main.py
```

## Example output

```text
Product                                                                Price
Lenovo X13 gen1 i5-10310U vPro/8GB/256SSD/W11 + zasilacz               1 550 zł z Pakietem Ochronnym

OLX Price: Lenovo X13 gen1 i5-10310U vPro/8GB/256SSD/W11 + zasilacz 1550.0 | Ceneo Price: 3499.0 | Cheaper by: 55.70%

CONDITION MET
Link to offer on OLX: https://www.olx.pl/d/oferta/example-link
```

## Notes

- The project depends on the current OLX and Ceneo page structure.
- If one of the sites changes selectors, parts of the script may stop working.
- Matching is based on product names, so results still need a manual check.