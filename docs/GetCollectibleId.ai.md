+++
title = "GetCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleId

Retrieves the unique collectible ID based on the provided category and collectible indices.

## Signature

```lua
GetCollectibleId(*luaindex* _topLevelIndex_, *luaindex:nilable* _categoryIndex_, *luaindex* _collectibleIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| topLevelIndex | luaindex | The top-level index of the collectible category. |
| categoryIndex | luaindex:nilable | The index of the collectible category. |
| collectibleIndex | luaindex | The index of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The unique collectible ID. |

## Example

```lua
local categoryIndex, subcategoryIndex = categoryData:GetCategoryIndicies()
local collectibleId = GetCollectibleId(categoryIndex, subcategoryIndex, collectibleIndex)
