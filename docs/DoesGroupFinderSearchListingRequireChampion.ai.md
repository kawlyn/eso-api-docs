+++
title = "DoesGroupFinderSearchListingRequireChampion"
api_version = "101051"
category = "Group & Instance"
+++

# DoesGroupFinderSearchListingRequireChampion

Checks whether a specific group finder search listing requires champion points.

## Signature

```lua
DoesGroupFinderSearchListingRequireChampion(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the group finder search listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requiresChampion | bool | True if the listing requires champion points, false otherwise. |

## Example

```lua
local index = 1
local requiresChampion = DoesGroupFinderSearchListingRequireChampion(index)
