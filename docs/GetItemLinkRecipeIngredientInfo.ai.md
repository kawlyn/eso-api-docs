+++
title = "GetItemLinkRecipeIngredientInfo"
api_version = "101051"
category = "General"
+++

# GetItemLinkRecipeIngredientInfo

Retrieves the name, amount owned, and amount required for a specific ingredient in a recipe item link.

## Signature

```lua
GetItemLinkRecipeIngredientInfo(string itemLink, luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link of the recipe. |
| index | luaindex | The index of the ingredient to retrieve information for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ingredientName | string | The name of the ingredient. |
| amountInInventoryAndBank | integer | The total amount of the ingredient owned in inventory and bank. |
| amountRequired | integer | The amount of the ingredient required to craft the recipe. |

## Example

```lua
local ingredientName, numOwned, numRequired = GetItemLinkRecipeIngredientInfo(itemLink, 1)
