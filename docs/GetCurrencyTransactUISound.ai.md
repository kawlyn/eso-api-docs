+++
title = "GetCurrencyTransactUISound"
api_version = "101051"
category = "General"
+++

# GetCurrencyTransactUISound

Returns the sound ID for a specific currency type used in UI transactions.

## Signature

```lua
GetCurrencyTransactUISound(*[CurrencyType|#CurrencyType]* _currencyType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | [CurrencyType|#CurrencyType] | The type of currency. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| soundId | string | The sound ID string. |

## Example

```lua
local soundId = GetCurrencyTransactUISound(currencyType)
if soundId and soundId ~= "" then
    PlaySound(soundId)
end
