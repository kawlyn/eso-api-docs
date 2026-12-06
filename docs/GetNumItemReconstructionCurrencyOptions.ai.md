+++
title = "GetNumItemReconstructionCurrencyOptions"
api_version = "101051"
category = "General"
+++

# GetNumItemReconstructionCurrencyOptions

Returns the number of available currency options for item reconstruction.

## Signature

```lua
GetNumItemReconstructionCurrencyOptions()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numCurrencyOptions | integer | The number of available currency options for item reconstruction. |

## Example

```lua
local numOptions = GetNumItemReconstructionCurrencyOptions()
for i = 1, numOptions do
    local optionType = GetItemReconstructionCurrencyOptionType(i)
    print("Option " .. i .. " is type: " .. optionType)
end
