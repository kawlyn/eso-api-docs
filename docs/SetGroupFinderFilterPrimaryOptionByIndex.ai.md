+++
title = "SetGroupFinderFilterPrimaryOptionByIndex"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderFilterPrimaryOptionByIndex

Sets the primary option for the group finder filter based on the specified index and selection state.

## Signature

```lua
SetGroupFinderFilterPrimaryOptionByIndex(luaindex index, bool setSelection)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the primary option to set. |
| setSelection | bool | True to select the option, false otherwise. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local value = 1
SetGroupFinderFilterPrimaryOptionByIndex(value, true)
