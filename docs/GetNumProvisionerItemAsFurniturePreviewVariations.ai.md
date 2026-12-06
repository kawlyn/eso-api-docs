+++
title = "GetNumProvisionerItemAsFurniturePreviewVariations"
api_version = "101051"
category = "General"
+++

# GetNumProvisionerItemAsFurniturePreviewVariations

Returns the number of preview variations for a provisioner item as furniture based on the specified recipe list and recipe indices.

## Signature

```lua
GetNumProvisionerItemAsFurniturePreviewVariations(luaindex recipeListIndex, luaindex recipeIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recipeListIndex | luaindex | The index of the recipe list. |
| recipeIndex | luaindex | The index of the recipe within the list. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numVariations | integer | The number of available preview variations. |

## Example

```lua
local numVariations = GetNumProvisionerItemAsFurniturePreviewVariations(recipeListIndex, recipeIndex)
