+++
title = "GetNumPlacedFurniturePreviewVariations"
api_version = "101051"
category = "General"
+++

# GetNumPlacedFurniturePreviewVariations

Returns the number of available variations for a placed furniture item.

## Signature

```lua
GetNumPlacedFurniturePreviewVariations(*id64* _furnitureId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the placed furniture item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numVariations | integer | The number of variations available for the furniture item. |

## Example

```lua
local numVariations = GetNumPlacedFurniturePreviewVariations(furnitureId)
