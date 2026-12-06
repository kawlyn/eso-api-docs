+++
title = "GetTradingHouseListingCounts"
api_version = "101051"
category = "General"
+++

# GetTradingHouseListingCounts

Returns the current number of active listings and the maximum number of listings allowed for the trading house.

## Signature

```lua
GetTradingHouseListingCounts()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentListingCount | integer | The current number of active listings. |
| maxListingCount | integer | The maximum number of listings allowed. |

## Example

```lua
local currentListings, maxListings = GetTradingHouseListingCounts()
