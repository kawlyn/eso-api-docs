+++
title = "GetItemLinkRecipeNumIngredients"
api_version = "101051"
category = "General"
+++

# GetItemLinkRecipeNumIngredients

Returns the number of ingredients required for a recipe associated with the provided item link.

## Signature

```lua
GetItemLinkRecipeNumIngredients(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link of the recipe. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numIngredients | integer | The number of ingredients required for the recipe. |

## Example

```lua
local numIngredients = GetItemLinkRecipeNumIngredients(itemLink)
