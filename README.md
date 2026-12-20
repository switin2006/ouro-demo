# ouro-demo

A tiny shop with **bugs planted on purpose**, to show [Ouro](https://github.com/switin2006/ouro) at work: label an issue, and Ouro opens a pull request with a proof that the bug is fixed.

## See it work

1. Open one of the [issues](https://github.com/switin2006/ouro-demo/issues).
2. Someone with write access adds the label `ouro`.
3. Watch it under [Actions](https://github.com/switin2006/ouro-demo/actions). After a few minutes, a pull request appears. It shows the same test failing before the fix and passing after it.

The tests in this repository pass, because none of them covers the planted bugs. That is why the issues are there.

The whole setup is one file: [`.github/workflows/ouro.yml`](.github/workflows/ouro.yml). To use Ouro in your own repository, follow the [guide](https://github.com/switin2006/ouro/blob/main/docs/github-helper.md).

## The shop

| File | What it does |
|---|---|
| `tinyshop/cart.py` | The shopping cart |
| `tinyshop/money.py` | Prices in whole cents |
| `tinyshop/invoice.py` | Invoices and when they are due |
| `tinyshop/catalog.py` | Products and search |

```bash
pip install pytest -e .
pytest
```
