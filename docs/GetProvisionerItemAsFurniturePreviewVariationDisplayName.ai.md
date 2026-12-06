+++
title = "GetProvisionerItemAsFurniturePreviewVariationDisplayName"
api_version = "101051"
category = "General"
+++

# GetProvisionerItemAsFurniturePreviewVariationDisplayName

Returns the display name of a specific furniture preview variation for a provisioner item.

## Signature

```lua
GetProvisionerItemAsFurniturePreviewVariationDisplayName(recipeListIndex, recipeIndex, variation)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recipeListIndex | luaindex | The index of the recipe list. |
| recipeIndex | luaindex | The index of the recipe. |
| variation | luaindex | The index of the variation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| variationDisplayName | string | The display name of the furniture preview variation. |

## Example

```lua
local variationName = GetProvisionerItemAsFurniturePreviewVariationDisplayName(recipeListIndex, recipeIndex, variationIndex)
