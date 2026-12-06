+++
title = "GetGroupFinderFilterSecondaryOptionByIndex"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderFilterSecondaryOptionByIndex

Returns the name and selection state of a secondary option in the group finder filter at the specified index.

## Signature

```lua
GetGroupFinderFilterSecondaryOptionByIndex(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the secondary option to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the secondary option. |
| setState | bool | Whether the option is currently selected. |

## Example

```lua
local IGNORE_CALLBACK = true
dropdown:ClearAllSelections()
for i = 1, GetGroupFinderFilterNumSecondaryOptions() do
    local _, isSet = GetGroupFinderFilterSecondaryOptionByIndex(i)
    if isSet then
        dropdown:SetSelected(i, IGNORE_CALLBACK)
    end
end
