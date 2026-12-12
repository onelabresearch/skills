---
name: cardinal
description: Use One Lab’s Cardinal public API to identify graded trading cards and sealed products, check the latest published Cardinal price, compare grades, or retrieve Cardinal and Card Ladder price history.
---

# Cardinal public pricing

Use an HTTP or web tool to make public GET requests to `https://api.onelab.im`.
No account, key, or local setup is needed. If given only this skill, ask which
card or sealed product the user wants to look up and whether they want a current
price or history. If they already gave a task, start with it.

## Identify the item

1. Search with `/api/catalog/search?search={text}&product_kind={kind}`.
   URL-encode the search text. Use `card` or `sealed`, or omit the kind if
   unknown. Read `items[].product`. Match the year, set, number, language,
   edition, variant, and pack or box format as applicable. If several fit,
   show the distinguishing details and ask which one. For catalog-only
   requests, return the matches here.
2. Use the matched `product_id` to get the right SKU from `items[]`.
   - Graded card — `/api/skus?product_id={product_id}&grading_authority={grader}&grade_label={grade}`.
     For PSA 10 use `PSA` and `10`. Ask for missing grading details before
     quoting. Choose the unqualified SKU unless a qualifier was requested.
   - Sealed product — `/api/skus?product_id={product_id}&sku_kind=sealed`.
3. Keep the exact `sku_id` for each requested comparison. If the user supplied
   one, verify it with `/api/skus/{sku_id}` and skip the search. Never substitute
   a nearby grade or use a graded price for a raw card.

## Get prices

**Latest Cardinal close** — GET `/api/skus/{sku_id}/prices`. Read
`latest_close.closing_price_major` and use `latest_close.reference_on` as the
price date. If freshness matters, also give `latest_close.source_through` as
the input cutoff.

**History** — GET `/api/products/{product_id}/history.json?source=cardinal`.
Use `source=card_ladder` for explicit Card Ladder or provider requests.
Filter `series[]` by exact `sku_id` before reading `points[]`. Use each
point’s `date`, `price_major`, and `price_basis`. Keep sources and bases
separate, including native history, collected values, and published estimates.
For changes over time, compare observations within the same series and give
the actual endpoint dates. Never fill gaps with sales.

## Answer

Lead with the exact product, grade if applicable, amount, top-level `currency`,
date, and source. Values ending in `_major` are already in major currency units.
Label the current quote as the latest published Cardinal reference close.
Link to the exact API response used. Distinguish an unresolved match, a missing
price, and a failed request. Never treat a missing close as zero.

For request details or a changed response shape, consult the
[agent guide](https://onelab.im/cardinal/agent-doc.txt) and
[OpenAPI contract](https://onelab.im/cardinal/api-contracts.json).
Use only documented public pricing endpoints. This API does not expose sales,
news, or private account data.
