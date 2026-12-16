# BibleBooksOrders

> [!IMPORTANT]
> **This repository is no longer maintained.** The Bible book orders are part of [BibleOrgSys](https://github.com/Freely-Given-org/BibleOrgSys):
>
> - the master data files: [BookOrders](https://github.com/Freely-Given-org/BibleOrgSys/tree/main/BibleOrgSys/DataFiles/BookOrders)
> - the Python module: [BibleBookOrders.py](https://github.com/Freely-Given-org/BibleOrgSys/blob/main/BibleOrgSys/Reference/BibleBookOrders.py)
>
> Please make any suggestions or corrections there.

Determining the display order for Bible books

Different Bible publications include different books, and put them in different orders. For example, the Hebrew Bible ends with Chronicles, and Lutheran Bibles put Hebrews and James after 3 John. This repository lists the book order for 17 traditions and publications, using the three-character BibleOrgSys [book codes](https://github.com/Freely-Given-org/BibleOrgSys/tree/main/Rust/bos_books_codes) (GEN, EXO, … REV).

Only the **order** is authoritative. A particular publication doesn't necessarily include every book that's listed.

This code and data was copied here from [BibleOrgSys](https://github.com/Freely-Given-org/BibleOrgSys) in December 2026 to try it as a separate package, but BibleOrgSys kept its own copy (including the improvements made here) and doesn’t use this package.

## Contents

- `BibleBooksOrders/sourceXML/`: one XML file for each book order system, plus the Relax NG schema (`BibleBookOrder.rnc`)
- `BibleBooksOrders/derivedFormats/`: the same data as JSON, Python, C, and pickle. These files are generated, so don't edit them.
- `BibleBooksOrders/*.py`: the Python package
- `Tests/`: tests of the code and of the data

## Using it from Python

```python
from BibleBooksOrders import BibleBookOrderSystems, BibleBookOrderSystem

BibleBookOrderSystems().loadData().getAvailableBookOrderSystemNames() # ['ALL', 'ArmenianNewTestament', …]

order = BibleBookOrderSystem( 'EuropeanBible' )
order.getBookOrderList()                # ['GEN', 'EXO', 'LEV', …]
order.getNextBookCode( 'MAL' )          # 'MAT'
order.correctlyOrdered( 'MAT', 'REV' )  # True
```

## Development

The `bos_books_codes_py` package isn't on PyPI yet, so it's built from a BibleOrgSys clone (which needs [Rust](https://rustup.rs/) and [uv](https://docs.astral.sh/uv/)). Clone both repositories into the same folder:

```bash
git clone https://github.com/Freely-Given-org/BibleOrgSys.git
git clone https://github.com/Freely-Given-org/BibleBooksOrders.git
cd BibleBooksOrders
uv run pytest
```

After changing or adding an XML file, regenerate the derived files:

```bash
uv run python -m BibleBooksOrders.BibleBookOrdersConverter --export
```

GitHub Actions runs the tests for each push to `main` and for each pull request. They check that every XML file is valid, only uses known book codes, and matches the derived files.

## Licence

The Python code is under the [Mozilla Public License 2.0](https://mozilla.org/MPL/2.0/), as it was in BibleOrgSys. The XML data is in the public domain.
