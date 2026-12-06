+++
title = "SetHousingEditorTrackedFurnitureId"
api_version = "101051"
category = "General"
+++

# SetHousingEditorTrackedFurnitureId

Sets the tracked furniture ID for the housing editor to a specified placed furniture item.

## Signature

```lua
SetHousingEditorTrackedFurnitureId(*id64* _placedFurnitureId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| placedFurnitureId | id64 | The ID of the placed furniture item to track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local furnitureId = housingObject:GetRetrievableFurnitureId()
SetHousingEditorTrackedFurnitureId(furnitureId)
