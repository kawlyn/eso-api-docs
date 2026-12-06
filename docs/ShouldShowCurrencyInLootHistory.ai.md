+++
title = "ShouldShowCurrencyInLootHistory"
api_version = "101051"
category = "General"
+++

# ShouldShowCurrencyInLootHistory

Checks whether a specific currency type should be displayed in the loot history.

## Signature

```lua
ShouldShowCurrencyInLootHistory(currencyType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | CurrencyType | The specific currency type to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| shouldShowInLootHistory | bool | True if the currency type should be shown in loot history, false otherwise. |

## Example

```lua
if ShouldShowCurrencyInLootHistory(currencyType) then
    -- Add currency entry logic
end
