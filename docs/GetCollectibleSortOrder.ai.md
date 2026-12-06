+++
title = "GetCollectibleSortOrder"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleSortOrder

Returns the sort order integer for a specific collectible.

## Signature

```lua
GetCollectibleSortOrder(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| sortOrder | integer | The sort order value for the collectible. |

## Example

```lua
local collectibleId = 12345
local sortOrder = GetCollectibleSortOrder(collectibleId)
print("Sort order is: " .. sortOrder)
