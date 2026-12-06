+++
title = "ClearCollectibleCategoryNewStatuses"
api_version = "101051"
category = "Collectibles"
+++

# ClearCollectibleCategoryNewStatuses

Clears the new status of a collectible category and its subcategory.

## Signature

```lua
ClearCollectibleCategoryNewStatuses(luaindex categoryIndex, luaindex:nilable subcategoryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryIndex | luaindex | The index of the collectible category. |
| subcategoryIndex | luaindex:nilable | The index of the subcategory within the collectible category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local categoryIndex = 1
local subcategoryIndex = 2
ClearCollectibleCategoryNewStatuses(categoryIndex, subcategoryIndex)
