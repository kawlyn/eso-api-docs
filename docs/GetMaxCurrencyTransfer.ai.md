+++
title = "GetMaxCurrencyTransfer"
api_version = "101051"
category = "General"
+++

# GetMaxCurrencyTransfer

Returns the maximum amount of a specified currency that can be transferred between two locations.

## Signature

```lua
GetMaxCurrencyTransfer(*[CurrencyType|#CurrencyType]* _currencyType_, *[CurrencyLocation|#CurrencyLocation]* _fromLocation_, *[CurrencyLocation|#CurrencyLocation]* _toLocation_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | [CurrencyType|#CurrencyType] | The type of currency to check. |
| fromLocation | [CurrencyLocation|#CurrencyLocation] | The source location of the currency. |
| toLocation | [CurrencyLocation|#CurrencyLocation] | The destination location for the currency. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxTransfer | integer | The maximum transferable amount of the specified currency. |

## Example

```lua
local maxAmount = GetMaxCurrencyTransfer(CURRENCY_TYPE_GOLD, CURRENCY_LOCATION_BANK, CURRENCY_LOCATION_CHARACTER)
