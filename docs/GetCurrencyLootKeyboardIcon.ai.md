+++
title = "GetCurrencyLootKeyboardIcon"
api_version = "101051"
category = "General"
+++

# GetCurrencyLootKeyboardIcon

Returns the texture path for the loot icon of a specific currency type on the keyboard interface.

## Signature

```lua
GetCurrencyLootKeyboardIcon(*[CurrencyType|#CurrencyType]* _currencyType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | [CurrencyType|#CurrencyType] | The type of currency to get the loot icon for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| iconPath | textureName | The texture path for the currency loot icon. |

## Example

```lua
local currencyType = CURRENCY_TYPE_GOLD
local lootIcon = GetCurrencyLootKeyboardIcon(currencyType)
