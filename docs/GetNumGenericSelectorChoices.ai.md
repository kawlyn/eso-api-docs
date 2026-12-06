+++
title = "GetNumGenericSelectorChoices"
api_version = "101051"
category = "General"
+++

# GetNumGenericSelectorChoices

Returns the number of available choices for a generic selector.

## Signature

```lua
GetNumGenericSelectorChoices()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numAvailableChoices | integer | Returns the number of available choices for a generic selector. |

## Example

```lua
local numGenericSelectorItems = GetNumGenericSelectorChoices()
for itemIndex = 1, numGenericSelectorItems do
    local selected = IsGenericSelectorChoiceSelectedAtIndex(itemIndex)
end
