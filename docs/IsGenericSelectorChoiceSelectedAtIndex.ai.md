+++
title = "IsGenericSelectorChoiceSelectedAtIndex"
api_version = "101051"
category = "General"
+++

# IsGenericSelectorChoiceSelectedAtIndex

Checks whether a specific choice at the given index is currently selected.

## Signature

```lua
IsGenericSelectorChoiceSelectedAtIndex(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the choice to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSelected | bool | `true` if the choice is selected, otherwise `false`. |

## Example

```lua
local numChoices = GetNumGenericSelectorChoices()
for i = 1, numChoices do
    local isSelected = IsGenericSelectorChoiceSelectedAtIndex(i)
    if isSelected then
        -- Handle selected state
    end
end
