+++
title = "GetNumExpiringMarketCurrencyInfos"
api_version = "101051"
category = "General"
+++

# GetNumExpiringMarketCurrencyInfos

Returns the number of expiring market currency entries.

## Signature

```lua
GetNumExpiringMarketCurrencyInfos()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numExpiringMarketCurrencyInfos | integer | The number of expiring market currency entries. |

## Example

```lua
local numExpiringMarketCurrencyInfos = GetNumExpiringMarketCurrencyInfos()
if numExpiringMarketCurrencyInfos == 0 then
    -- Handle empty state
end
