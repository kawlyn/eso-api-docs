+++
title = "GetCollectibleCategoryId"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleCategoryId

Returns the unique ID for a collectible category based on its top-level and subcategory indices.

## Signature

```lua
GetCollectibleCategoryId(luaindex topLevelIndex, luaindex:nilable subCategoryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| topLevelIndex | luaindex | The index of the top-level collectible category. |
| subCategoryIndex | luaindex:nilable | The index of the subcategory, or nil for top-level categories. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryId | integer | The unique ID for the collectible category. |

## Example

```lua
local categoryIndex, subcategoryIndex = self:GetCategoryIndices()
local categoryId = GetCollectibleCategoryId(categoryIndex, subcategoryIndex)
