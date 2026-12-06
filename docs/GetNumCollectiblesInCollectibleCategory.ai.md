+++
title = "GetNumCollectiblesInCollectibleCategory"
api_version = "101051"
category = "Collectibles"
+++

# GetNumCollectiblesInCollectibleCategory

Returns the number of collectibles in a specific collectible category.

## Signature

```lua
GetNumCollectiblesInCollectibleCategory(*luaindex* _topLevelIndex_, *luaindex:nilable* _subCategoryIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| topLevelIndex | luaindex | The index of the collectible category. |
| subCategoryIndex | luaindex:nilable | The index of the subcategory, or nil for the top level. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numCollectibles | integer | The number of collectibles in the specified category. |

## Example

```lua
local numCollectibles = GetNumCollectiblesInCollectibleCategory(categoryIndex, subcategoryIndex)
