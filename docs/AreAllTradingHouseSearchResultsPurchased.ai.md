+++
title = "AreAllTradingHouseSearchResultsPurchased"
api_version = "101051"
category = "General"
+++

# AreAllTradingHouseSearchResultsPurchased

Checks if all trading house search results have been purchased.

## Signature

```lua
AreAllTradingHouseSearchResultsPurchased()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| allResultsPurchased | bool | True if all trading house search results have been purchased, false otherwise. |

## Example

```lua
if AreAllTradingHouseSearchResultsPurchased() then
    self:SetSearchState(TRADING_HOUSE_SEARCH_STATE_COMPLETE, TRADING_HOUSE_SEARCH_OUTCOME_ALL_RESULTS_PURCHASED)
end
