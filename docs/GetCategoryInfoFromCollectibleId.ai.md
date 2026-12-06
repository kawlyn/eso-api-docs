+++
title = "GetCategoryInfoFromCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetCategoryInfoFromCollectibleId

Retrieves the top-level index, category index, and collectible index for a specific collectible ID.

## Signature

```lua
GetCategoryInfoFromCollectibleId(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| topLevelIndex | luaindex:nilable | The top-level index of the collectible's category. |
| categoryIndex | luaindex:nilable | The category index of the collectible. |
| collectibleIndex | luaindex:nilable | The index of the collectible within its category. |

## Example

```lua
local topLevelIndex, categoryIndex, collectibleIndex = GetCategoryInfoFromCollectibleId(collectibleId)
