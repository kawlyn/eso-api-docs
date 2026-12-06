+++
title = "GetCurrencyLootGamepadIcon"
api_version = "101051"
category = "General"
+++

# GetCurrencyLootGamepadIcon

Returns the loot icon path for a specific currency type in gamepad mode.

## Signature

```lua
GetCurrencyLootGamepadIcon(*[CurrencyType|#CurrencyType]* _currencyType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | [CurrencyType|#CurrencyType] | The type of currency to get the icon for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| iconPath | textureName | The path to the loot icon texture. |

## Example

```lua
local currencyType = CURRENCY_TYPE_GOLD
local lootIcon = GetCurrencyLootGamepadIcon(currencyType)
