+++
title = "GetCollectibleCategoryNameByCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleCategoryNameByCollectibleId

Returns the name of the category associated with a given collectible ID.

## Signature

```lua
GetCollectibleCategoryNameByCollectibleId(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryName | string | The name of the category associated with the collectible. |

## Example

```lua
local categoryName = GetCollectibleCategoryNameByCollectibleId(collectibleId)
