# Flammen Rides Unicycles — Sprint 3

A Python-based prototype for configuring a unicycle from a catalog of parts,
brands, sizes, and options. This folder contains the Discussion 10B Sprint 3
submission, including the configurator, checkout, order storage, and tax data.

## Overview

Flammen Rides Unicycles is a learning-focused project designed to demonstrate:

- structured product data in a JSON catalog
- menu generation from inventory catalogs
- component compatibility rules
- interactive customization flow
- order data collection for billing and shipping
- JSON export of configuration data

The project is built as a prototype and is intended to reflect best practices for maintainable, readable code and clear product-data organization.

## Project Status

This project is an educational prototype, not a production e-commerce
platform. Checkout uses a fixed base price rather than calculating prices from
the selected components.

## Running the Program

From this folder, use Python 3.12 or newer:

```bash
python3 main.py
```

The main menu offers options to build, view, update, and delete orders.
Submitting, updating, or deleting an order changes `orders.json` in this folder.
Run the included state tax tests from this folder with:

```bash
python3 -m unittest discover -s tests -v
```

## Features

- Unicycle brand and model selection
- Wheel size and tire compatibility filtering
- Rim, saddle, seatpost, crank, and pedal selection
- Optional brake support logic
- Billing and shipping information collection
- Structured order data for final review
- Persistent order history in `orders.json`
- Top-level menu to create, view, update, and delete orders
- State-level sales tax estimates based on the shipping destination

Seatposts must match the selected frame model's `seatpost_diameter_mm` and the
saddle's mount style; seatpost `compatible_brands` entries are not used for
matching. Frames without an available compatible seatpost and saddle are
excluded from the frame menu, and saddles without a matching seatpost are
excluded from the saddle menu. Missing or invalid frame diameters are reported
as catalog errors rather than guessed. The QX RGB 29 currently has only a
Pivotal seatpost in the catalog.
After a configuration edit, existing components are checked for compatibility.
If another section must change, the customer can update it or cancel the edit.
Editing billing also prompts the customer to review shipping.
The configurator displays the selections made so far before each build section
and when editing sections.

Frame seatpost-diameter references:

- Nimbus [Hatchet 27.5](https://www.unicycle.co.uk/product/27-nimbus-hatchet-muni-unicycle-grey/)
  and [Oracle frames](https://www.unicycle.co.uk/product/nimbus-oracle-disc-unicycle-frame/):
  25.4 mm.
- [Kris Holm frames](https://www.krisholm.com/en/gear/component/frames):
  27.2 mm.
- QU-AX Muni [24](https://jwseurope.com/muni-mountain-unicycles/261-qu-ax-muni-24-unicycle.html)
  and [27.5](https://qu-ax.de/catalog/QU-AX-Muni-584-mm-275-black): 25.4 mm;
  [QX RGB 29](https://www.circus-expert.com/qx-rgb-muni-29-inch-with-disc-brake-red.html):
  31.6 mm.
- [Mad4One URC frames](https://www.mad4one.com/gb/frames/520-mad4one-frame-muni-m.html):
  25.4 mm.
- Club [20](https://www.unicycle.co.uk/product/20-club-freestyle-unicycle-with-white-tyre/)
  and [24](https://www.clubunicycles.com/24-club-freestyle-unicycle/):
  25.4 mm.
- The [QU-AX Pivotal seatpost](https://qu-ax.de/catalog/QU-AX-Pivotal-Seatpost-aluminum-316-mm)
  is 31.6 mm in diameter and 500 mm long.

The configurator checks the listed diameter and mount specifications, not every
physical fit or safety requirement. Verify parts and clamp compatibility against
the exact frame and component versions before assembly.

## Product Catalog

`product_catalog.json` is the current source of truth for product data.
`dictionaries.py` uses `get_catalog()` to lazily load and cache it via
`load_catalog()`, avoiding catalog disk I/O at import time. The loader validates
the JSON object and required sections, raising a clear `RuntimeError` if the
file is missing, unreadable, or invalid. The app does not need a database
connection in this mode.

Edit `product_catalog.json` when changing the catalog.

## Order History

Submitted orders are appended to `orders.json` in this folder. Each order
contains an invoice number, configuration, customer and shipping details, and
financial totals. The human-readable invoice, with the invoice number at the
top, is displayed before the customer confirms submission.
`order_storage.py` provides functions to read, create,
update, and delete saved orders; writes replace the JSON file atomically so an
interrupted save does not leave a partially written order history.
Saved orders retain their recorded financial totals when viewed; totals are
recalculated when an order is updated.

## State Sales Tax

`state_sales_tax.json` maps each supported state or DC postal code to its
state-level rate as a decimal fraction. Rates were checked on December 6, 2026,
using the Tax Foundation's [2026 midyear state and local sales tax table](https://taxfoundation.org/data/all/state/2026-sales-tax-rates-midyear/),
which reports state rates effective July 1, 2026. The file contains state-level
rates only; it does not include variable city, county, or other local rates.
Alaska's entry is zero even though some Alaska localities impose sales taxes.
The source includes mandatory statewide local add-ons in the reported state
rates for California, Utah, and Virginia. New Mexico's rate is its statewide
gross receipts tax rate.

Checkout selects the rate using the shipping destination state and applies it
to the existing taxable subtotal; shipping remains untaxed. This is a
state-level estimate, not a complete tax calculation. Review and update the
rate data and this source/effective-date note before future releases.
The loader requires an entry for every supported state and DC and reports
missing or invalid data rather than silently selecting a default rate.

## Reflection

**How do Keyword Arguments make your `main()` function easier to read for a new developer?**

By using Keyword Arguments, it's easier to follow values through the code which
makes understanding/troubleshooting/debugging/updating the code easier to do in
the future.

## Directory Structure

```text
10B_Sprint_Submission/
├── README.md                  # Project and submission documentation
├── checkout.py                # Billing, shipping, invoices, and totals
├── configurator.py            # Component selection and compatibility checks
├── dictionaries.py            # Catalog and state tax data loading
├── emoji-comment-legend.md    # Comment conventions
├── main.py                    # Application entry point and top-level menu
├── order_management.py        # Build, review, edit, and saved-order workflows
├── order_storage.py           # Persistent order history and CRUD operations
├── orders.json                # Saved order history
├── pos_defaults.py            # POS constants
├── product_catalog.json       # Source-of-truth product catalog
├── state_sales_tax.json       # Management-maintained state tax-rate data
├── tests/
│   └── test_state_tax.py      # State tax calculation and validation tests
└── ui.py                      # Shared prompts and configuration display
```