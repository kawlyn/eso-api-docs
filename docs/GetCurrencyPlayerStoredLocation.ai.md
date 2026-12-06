+++
title = "GetCurrencyPlayerStoredLocation"
api_version = "101051"
category = "General"
+++

# GetCurrencyPlayerStoredLocation

Returns the location where the player stores a specific currency type.

## Signature

```lua
GetCurrencyPlayerStoredLocation([CurrencyType|#CurrencyType] currencyType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | [CurrencyType|#CurrencyType] | The type of currency to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyLocation | [CurrencyLocation|#CurrencyLocation] | The location where the player stores the currency. |

## Example

```lua
local location = GetCurrencyPlayerStoredLocation(CURT_MONEY)
local amount = GetCurrencyAmount(CURT_MONEY, location)
