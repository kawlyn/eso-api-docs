+++
title = "GetItemReconstructionCurrencyOptionType"
api_version = "101051"
category = "General"
+++

# GetItemReconstructionCurrencyOptionType

Returns the currency type associated with a specific item reconstruction option index.

## Signature

```lua
GetItemReconstructionCurrencyOptionType(luaindex currencyOptionIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyOptionIndex | luaindex | The index of the reconstruction currency option. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | CurrencyType | The currency type for the specified reconstruction option. |

## Example

```lua
for currencyOptionIndex = 1, GetNumItemReconstructionCurrencyOptions() do
    local currencyType = GetItemReconstructionCurrencyOptionType(currencyOptionIndex)
    print(currencyType)
end
