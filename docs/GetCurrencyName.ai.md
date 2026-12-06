+++
title = "GetCurrencyName"
api_version = "101051"
category = "General"
+++

# GetCurrencyName

Returns the localized name of a currency type based on singular/plural and case settings.

## Signature

```lua
GetCurrencyName([CurrencyType|#CurrencyType] currencyType, bool isSingular, bool isLower)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | [CurrencyType|#CurrencyType] | The type of currency. |
| isSingular | bool | True to use the singular form, false to use the plural form. |
| isLower | bool | True to return the name in lowercase, false to return it in uppercase. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The localized currency name. |

## Example

```lua
local currencyType = CURT_MONEY
local isSingular = false
local isLower = false
local currencyName = GetCurrencyName(currencyType, isSingular, isLower)
