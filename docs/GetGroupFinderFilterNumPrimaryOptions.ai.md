+++
title = "GetGroupFinderFilterNumPrimaryOptions"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderFilterNumPrimaryOptions

Returns the number of primary options available for the current group finder filter.

## Signature

```lua
GetGroupFinderFilterNumPrimaryOptions()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numOptions | integer | The number of primary options available for the group finder filter. |

## Example

```lua
local function GetNumPrimaryOptions()
    return GetGroupFinderFilterNumPrimaryOptions()
end

ZO_GroupFinder_PopulateOptionsDropdown(self.primaryOptionDropdownSingleSelect, GetNumPrimaryOptions, GetGroupFinderFilterPrimaryOptionByIndex, OnPrimarySelection, defaultText)
