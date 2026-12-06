+++
title = "CanCurrencyBeStoredInLocation"
api_version = "101051"
category = "General"
+++

# CanCurrencyBeStoredInLocation

Determines whether a specific currency type can be stored in a specified location.

## Signature

```lua
CanCurrencyBeStoredInLocation([CurrencyType|#CurrencyType] currencyType, [CurrencyLocation|#CurrencyLocation] currencyLocation)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | [CurrencyType|#CurrencyType] | The type of currency to check. |
| currencyLocation | [CurrencyLocation|#CurrencyLocation] | The location to check against. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBeStored | bool | True if the currency can be stored in the specified location, false otherwise. |

## Example

```lua
if CanCurrencyBeStoredInLocation(CURT_GOLD, CURRENCY_LOCATION_BANK) then
    -- Logic to handle the currency in the bank
end
