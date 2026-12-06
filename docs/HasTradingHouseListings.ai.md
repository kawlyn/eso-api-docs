+++
title = "HasTradingHouseListings"
api_version = "101051"
category = "General"
+++

# HasTradingHouseListings

Checks whether the player currently has any items listed on the trading house.

## Signature

```lua
HasTradingHouseListings()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasListing | bool | `True` if the player has items listed, `false` otherwise. |

## Example

```lua
if HasTradingHouseListings() then
    self:RebuildListingsScrollList()
else
    self:ClearListedItems()
end
