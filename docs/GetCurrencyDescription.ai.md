+++
title = "GetCurrencyDescription"
api_version = "101051"
category = "General"
+++

# GetCurrencyDescription

Returns the description string for a specific currency type.

## Signature

```lua
GetCurrencyDescription(*[CurrencyType|#CurrencyType]* _currencyType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | CurrencyType | Identifier for the currency type. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description string for the specified currency type. |

## Example

```lua
local description = GetCurrencyDescription(currencyType)
