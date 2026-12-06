+++
title = "ShouldShowCurrencyInCurrencyPanel"
api_version = "101051"
category = "General"
+++

# ShouldShowCurrencyInCurrencyPanel

Determines whether a specific currency type should be displayed in a currency panel.

## Signature

```lua
ShouldShowCurrencyInCurrencyPanel([CurrencyType|#CurrencyType] currencyType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | [CurrencyType|#CurrencyType] | The specific currency type to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| shouldShowInCurrencyPanel | bool | True if the currency should be shown in the panel, false otherwise. |

## Example

```lua
local currencyType = CURT_GOLD
if ShouldShowCurrencyInCurrencyPanel(currencyType) then
    -- Logic to display the currency
end
