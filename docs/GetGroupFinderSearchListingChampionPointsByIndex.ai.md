+++
title = "GetGroupFinderSearchListingChampionPointsByIndex"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderSearchListingChampionPointsByIndex

Returns the champion points for a specific group finder search listing index.

## Signature

```lua
GetGroupFinderSearchListingChampionPointsByIndex(index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the group finder search listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| championPoints | integer | The champion points of the listing. |

## Example

```lua
local points = GetGroupFinderSearchListingChampionPointsByIndex(1)
