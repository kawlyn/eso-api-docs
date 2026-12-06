+++
title = "ExecuteTradingHouseSearch"
api_version = "101051"
category = "General"
+++

# ExecuteTradingHouseSearch

Executes a search in the trading house interface with the specified page, sort field, sort order, and filter settings.

## Signature

```lua
ExecuteTradingHouseSearch(*integer* _page_, *[TradingHouseSortField|#TradingHouseSortField]* _sortField_, *bool* _sortAscending_, *bool* _useLastExecutedSearchFilters_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| page | integer | The page number to display in the trading house results. |
| sortField | [TradingHouseSortField|#TradingHouseSortField] | The field to sort the results by. |
| sortAscending | bool | Whether to sort the results in ascending order. |
| useLastExecutedSearchFilters | bool | Whether to use the filters from the last executed search. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local page = 1
local sortField = TRADING_HOUSE_SORT_FIELD_PRICE
local sortAscending = true
local useLastExecutedSearchFilters = false
ExecuteTradingHouseSearch(page, sortField, sortAscending, useLastExecutedSearchFilters)
