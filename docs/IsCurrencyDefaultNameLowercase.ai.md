+++
title = "IsCurrencyDefaultNameLowercase"
api_version = "101051"
category = "General"
+++

# IsCurrencyDefaultNameLowercase

Checks whether the default name for a specified currency type is lowercase.

## Signature

```lua
IsCurrencyDefaultNameLowercase(*[CurrencyType|#CurrencyType]* _currencyType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | [CurrencyType|#CurrencyType] | The currency type to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| defaultIsLowercase | bool | True if the default name is lowercase, false otherwise. |

## Example

```lua
local isDefaultLowercase = IsCurrencyDefaultNameLowercase(CURRENCY_TYPE_GOLD)
