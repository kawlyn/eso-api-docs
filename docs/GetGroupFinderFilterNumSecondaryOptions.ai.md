+++
title = "GetGroupFinderFilterNumSecondaryOptions"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderFilterNumSecondaryOptions

Returns the number of secondary options available for a Group Finder filter.

## Signature

```lua
GetGroupFinderFilterNumSecondaryOptions()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numOptions | integer | The number of secondary options available for the filter. |

## Example

```lua
for i = 1, GetGroupFinderFilterNumSecondaryOptions() do
    local _, isSet = GetGroupFinderFilterSecondaryOptionByIndex(i)
    if isSet then
        dropdown:SetSelected(i, true)
    end
end
