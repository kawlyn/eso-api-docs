+++
title = "GetCurrencyKeyboardColor"
api_version = "101051"
category = "General"
+++

# GetCurrencyKeyboardColor

Returns the red, green, and blue color values for a specific currency type on the keyboard interface.

## Signature

```lua
GetCurrencyKeyboardColor(currencyType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | CurrencyType | The specific currency type to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| red | number | The red component of the color. |
| green | number | The green component of the color. |
| blue | number | The blue component of the color. |

## Example

```lua
local r, g, b = GetCurrencyKeyboardColor(currencyType)
