+++
title = "GetGroupFinderFilterCategory"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderFilterCategory

Returns the currently selected category for the group finder search.

## Signature

```lua
GetGroupFinderFilterCategory()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| category | GroupFinderCategory | The currently selected category for the group finder search. |

## Example

```lua
local currentCategory = GetGroupFinderFilterCategory()
