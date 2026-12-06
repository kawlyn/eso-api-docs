+++
title = "GetCurrencyGamepadIcon"
api_version = "101051"
category = "General"
+++

# GetCurrencyGamepadIcon

Retrieves the gamepad icon and percentage size for a specified currency type.

## Signature

```lua
GetCurrencyGamepadIcon(*[CurrencyType|#CurrencyType]* _currencyType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | CurrencyType | The type of currency to retrieve the icon for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| iconPath | textureName | The path to the gamepad icon texture. |
| percentOfLineSize | integer | The percentage of the line size occupied by the icon. |

## Example

```lua
local gamepadTexture, gamepadPercentOfLineSize = GetCurrencyGamepadIcon(currencyType)
