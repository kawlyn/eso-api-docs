+++
title = "GetCurrencyAcquiredUISound"
api_version = "101051"
category = "General"
+++

# GetCurrencyAcquiredUISound

Returns the sound ID string associated with acquiring a specific currency type.

## Signature

```lua
GetCurrencyAcquiredUISound(*[CurrencyType|#CurrencyType]* _currencyType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | [CurrencyType|#CurrencyType] | Identifies the currency type to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| soundId | string | The sound ID string to play when the currency is acquired. |

## Example

```lua
local soundId = GetCurrencyAcquiredUISound(currencyType)
if soundId and soundId ~= "" then
    PlaySound(soundId)
end
