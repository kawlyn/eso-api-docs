+++
title = "GetNumTradingHouseListings"
api_version = "101051"
category = "General"
+++

# GetNumTradingHouseListings

Returns the total number of listings currently available in the trading house.

## Signature

```lua
GetNumTradingHouseListings()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numListings | integer | The total number of listings currently available in the trading house. |

## Example

```lua
for i = 1, GetNumTradingHouseListings() do
    local itemData = ZO_TradingHouse_CreateListingItemData(i)
    if itemData then
        -- Process item data
    end
end
