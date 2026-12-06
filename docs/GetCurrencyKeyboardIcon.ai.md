+++
title = "GetCurrencyKeyboardIcon"
api_version = "101051"
category = "General"
+++

# GetCurrencyKeyboardIcon

Returns the icon path and size percentage for a specific currency type in the keyboard interface.

## Signature

```lua
GetCurrencyKeyboardIcon(currencyType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | [CurrencyType|#CurrencyType] | The specific currency type to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| iconPath | textureName | The path to the currency icon texture. |
| percentOfLineSize | integer | The percentage of the line size occupied by the icon. |

## Example

```lua
local iconPath, percentOfLineSize = GetCurrencyKeyboardIcon(CURT_CROWNS)
