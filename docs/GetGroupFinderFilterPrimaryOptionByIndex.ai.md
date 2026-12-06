+++
title = "GetGroupFinderFilterPrimaryOptionByIndex"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderFilterPrimaryOptionByIndex

Returns the name and selection state of a primary group finder filter option at the specified index.

## Signature

```lua
GetGroupFinderFilterPrimaryOptionByIndex(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the primary option to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the primary option. |
| setState | bool | Whether the option is currently selected. |

## Example

```lua
local totalDifficulties = 3
local availableDifficulties = GetGroupFinderFilterNumPrimaryOptions()
for i = 1, totalDifficulties do
    if i <= availableDifficulties then
        local _, isSet = GetGroupFinderFilterPrimaryOptionByIndex(i)
        if isSet then
            print("Option " .. i .. " is selected")
        end
    end
end
