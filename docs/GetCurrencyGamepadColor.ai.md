+++
title = "GetCurrencyGamepadColor"
api_version = "101051"
category = "General"
+++

# GetCurrencyGamepadColor

Returns the red, green, and blue color components for a specific currency type in gamepad UI.

## Signature

```lua
GetCurrencyGamepadColor(*[CurrencyType|#CurrencyType]* _currencyType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | [CurrencyType|#CurrencyType] | Identifies the currency type to retrieve the color for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| red | number | The red component of the currency's gamepad color. |
| green | number | The green component of the currency's gamepad color. |
| blue | number | The blue component of the currency's gamepad color. |

## Example

```lua
local currencyType = CURRENCY_GOLD
local r, g, b = GetCurrencyGamepadColor(currencyType)
local colorDef = ZO_ColorDef:New(r, g, b)
