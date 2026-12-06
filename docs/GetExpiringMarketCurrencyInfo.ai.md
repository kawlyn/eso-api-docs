+++
title = "GetExpiringMarketCurrencyInfo"
api_version = "101051"
category = "General"
+++

# GetExpiringMarketCurrencyInfo

Retrieves the amount and time remaining for an expiring market currency entry.

## Signature

```lua
GetExpiringMarketCurrencyInfo(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the expiring market currency entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| marketCurrencyAmount | integer | The amount of the expiring market currency. |
| timeLeftSeconds | number | The time remaining in seconds until the currency expires. |

## Example

```lua
local currencyAmount, timeLeftS = GetExpiringMarketCurrencyInfo(1)
