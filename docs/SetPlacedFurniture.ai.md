+++
title = "SetPlacedFurniture"
api_version = "101051"
category = "General"
+++

# SetPlacedFurniture

Sets the placed furniture data for the tooltip context.

## Signature

```lua
SetPlacedFurniture(id64 placedFurnitureId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| placedFurnitureId | id64 | Sets the placed furniture data for the tooltip context. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ItemTooltip:SetPlacedFurniture(furnitureObject.retrievableFurnitureId)
