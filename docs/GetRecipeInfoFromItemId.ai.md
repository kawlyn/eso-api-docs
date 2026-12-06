+++
title = "GetRecipeInfoFromItemId"
api_version = "101051"
category = "General"
+++

# GetRecipeInfoFromItemId

Retrieves information about a recipe associated with the specified item ID, including the crafting station type and recipe indices.

## Signature

```lua
GetRecipeInfoFromItemId(*integer* _itemId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemId | integer | The item ID of the recipe. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| craftingStationType | [TradeskillType|#TradeskillType]:nilable | The crafting station type required for the recipe. |
| recipeListIndex | luaindex:nilable | The index of the recipe list. |
| recipeIndex | luaindex:nilable | The index of the recipe within the list. |

## Example

```lua
local craftingStationType = GetRecipeInfoFromItemId(itemId)
