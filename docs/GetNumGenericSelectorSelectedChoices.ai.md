+++
title = "GetNumGenericSelectorSelectedChoices"
api_version = "101051"
category = "General"
+++

# GetNumGenericSelectorSelectedChoices

Returns the number of currently selected choices in a generic selector.

## Signature

```lua
GetNumGenericSelectorSelectedChoices()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSelectedChoices | integer | The number of currently selected choices in a generic selector. |

## Example

```lua
local numCurrentSelections = GetNumGenericSelectorSelectedChoices()
if numCurrentSelections >= GetMinGenericSelectorChoices() and numCurrentSelections <= GetMaxGenericSelectorChoices() then
    -- Handle valid selection
end
