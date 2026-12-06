+++
title = "SetGenericSelectorChoiceSelectedAtIndex"
api_version = "101051"
category = "General"
+++

# SetGenericSelectorChoiceSelectedAtIndex

Sets the selected state of a choice in a generic selector at the specified index.

## Signature

```lua
SetGenericSelectorChoiceSelectedAtIndex(luaindex index, bool selected)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the choice to set. |
| selected | bool | True to select the choice, false to deselect. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| success | bool | True if the selection was successfully updated, false otherwise. |

## Example

```lua
local success = SetGenericSelectorChoiceSelectedAtIndex(1, true)
