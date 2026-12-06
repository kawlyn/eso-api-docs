+++
title = "SetGroupFinderFilterSecondaryOptionByIndex"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderFilterSecondaryOptionByIndex

Sets the state of a secondary option filter in the Group Finder interface.

## Signature

```lua
SetGroupFinderFilterSecondaryOptionByIndex(luaindex index, bool setState)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the secondary option to set. |
| setState | bool | The state to apply to the option. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local function OnSelectionBlockedCallback(item)
    SetGroupFinderFilterSecondaryOptionByIndex(item.value, dropdown:IsItemSelected(item))
end
