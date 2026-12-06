+++
title = "GetNextKnownRecipeForCraftingStation"
api_version = "101051"
category = "General"
+++

# GetNextKnownRecipeForCraftingStation

Returns the index of the next known recipe for a specific crafting station type within a recipe list.

## Signature

```lua
GetNextKnownRecipeForCraftingStation(luaindex recipeListIndex, [TradeskillType|#TradeskillType] requiredCraftingStationType, luaindex:nilable lastRecipeIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recipeListIndex | luaindex | The index of the recipe list to search. |
| requiredCraftingStationType | [TradeskillType|#TradeskillType] | The type of crafting station required for the recipe. |
| lastRecipeIndex | luaindex:nilable | The index of the last known recipe to start searching from. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextRecipeIndex | luaindex:nilable | The index of the next known recipe, or nil if no more recipes exist. |

## Example

```lua
local nextIndex = GetNextKnownRecipeForCraftingStation(recipeListIndex, craftingStationType, lastIndex)
