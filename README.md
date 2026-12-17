# yerevan-city-cli

Search the [Yerevan City](https://www.yerevan-city.am/shop/home) grocery catalogue from your terminal. Compare current and regular prices in Armenian drams, filter discounts and open product links. No account or API key required.

## Quick start

Requires Python 3.9+ and curl on your PATH. No Python packages to install.

```sh
git clone https://github.com/didaleks/yerevan-city-cli.git
cd yerevan-city-cli
./yerevan-city coffee
./yerevan-city --sales --lang ru "зелёный чай" кофе
./yerevan-city --lang hy --json "խնձոր"
```

Each argument runs a separate search. Quote multi-word phrases. Results are combined by product ID. The store controls search matching and ranking.

| Option | Effect |
| --- | --- |
| `--sales` | Request discounted products and skip results without a discount |
| `--lang en\|hy\|ru` | Choose product names, default English. The query is sent as typed. |
| `--pages N` | Fetch up to N pages per query, 20 items per page. Default 1, maximum 20. |
| `--json` | Print a JSON array instead of tab-separated rows |

`price_amd` includes any discount. `regular_amd` is the original price. Both are rounded to whole drams per listed item or kilogram (`unit`). Check the store for final prices and availability.

No matches produce empty text or `[]`. Failed searches exit with a nonzero status and an error on stderr.

## Scope and privacy

This unofficial, read-only tool sends search terms to Yerevan City over HTTPS. It does not access carts, order history or browser sessions. Use modest queries and follow the [store terms](https://www.yerevan-city.am/shop/terms-conditions). The undocumented endpoint can change.

The [yerevan-city-mcp project](https://github.com/tjvjk/yerevan-city-mcp) helped identify the search endpoint. This Python CLI uses its own implementation and does not bundle the MCP server. The [MIT license](LICENSE) covers this project's code. The store controls access to its service and catalogue.

## Tests

Run `python3 -m unittest -v` from the repository root. Tests use synthetic data and run offline.
