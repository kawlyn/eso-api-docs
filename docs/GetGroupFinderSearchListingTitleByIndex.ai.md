+++
title = "GetGroupFinderSearchListingTitleByIndex"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderSearchListingTitleByIndex

Returns the title of a group finder search listing at the specified index.

## Signature

```lua
GetGroupFinderSearchListingTitleByIndex(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the group finder search listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| title | string | The title of the group finder search listing. |

## Example

```lua
local index = 1
local title = GetGroupFinderSearchListingTitleByIndex(index)
