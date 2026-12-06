+++
title = "GetPlacedFurniturePreviewVariationDisplayName"
api_version = "101051"
category = "General"
+++

# GetPlacedFurniturePreviewVariationDisplayName

Returns the display name of a specific variation for a placed furniture preview.

## Signature

```lua
GetPlacedFurniturePreviewVariationDisplayName(id64 furnitureId, luaindex variation)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the placed furniture. |
| variation | luaindex | The index of the variation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| variationDisplayName | string | The display name of the variation. |

## Example

```lua
local variationName = GetPlacedFurniturePreviewVariationDisplayName(furnitureId, variationIndex)
