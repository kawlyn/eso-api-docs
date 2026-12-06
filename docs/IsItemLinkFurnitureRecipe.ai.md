+++
title = "IsItemLinkFurnitureRecipe"
api_version = "101051"
category = "General"
+++

# IsItemLinkFurnitureRecipe

Checks if the provided item link represents a furniture recipe.

## Signature

```lua
IsItemLinkFurnitureRecipe(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isFurnitureRecipe | bool | True if the item link is a furniture recipe, false otherwise. |

## Example

```lua
local isFurnitureRecipe = IsItemLinkFurnitureRecipe(itemLink)
