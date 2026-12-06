+++
title = "ShowMarketAndSearch"
api_version = "101051"
category = "General"
+++

# ShowMarketAndSearch

Opens the Crown Store and performs a search for the specified string, using the provided operation context.

## Signature

```lua
ShowMarketAndSearch(*string* _marketProductSearchString_, *[MarketOpenOperation|#MarketOpenOperation]* _source_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductSearchString | string | The search string to use in the Crown Store. |
| source | [MarketOpenOperation|#MarketOpenOperation] | The context for opening the market (e.g., Zone Stories, Crown Crates). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ShowMarketAndSearch("Crown Crates", MARKET_OPEN_OPERATION_CROWN_CRATES)
