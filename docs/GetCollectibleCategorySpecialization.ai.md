+++
title = "GetCollectibleCategorySpecialization"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleCategorySpecialization

Returns the specialization type for a collectible category given its index.

## Signature

```lua
GetCollectibleCategorySpecialization(*luaindex* _topLevelIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| topLevelIndex | luaindex | The index of the collectible category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| specialization | [CollectibleCategorySpecialization|#CollectibleCategorySpecialization] | The specialization type of the category. |

## Example

```lua
local categoryIndex = 1
local specialization = GetCollectibleCategorySpecialization(categoryIndex)
