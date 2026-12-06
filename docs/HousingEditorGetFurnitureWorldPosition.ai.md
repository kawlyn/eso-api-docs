+++
title = "HousingEditorGetFurnitureWorldPosition"
api_version = "101051"
category = "General"
+++

# HousingEditorGetFurnitureWorldPosition

Returns the world position of a specific furniture item in the housing editor.

## Signature

```lua
HousingEditorGetFurnitureWorldPosition(*id64* _furnitureId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The unique identifier of the furniture item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| worldX | integer | The world X coordinate. |
| worldY | integer | The world Y coordinate. |
| worldZ | integer | The world Z coordinate. |

## Example

```lua
local worldX, worldY, worldZ = HousingEditorGetFurnitureWorldPosition(furnitureId)
