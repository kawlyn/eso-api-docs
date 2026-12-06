+++
title = "HousingEditorGetSelectedFurnitureYAxisRotationOffset"
api_version = "101051"
category = "General"
+++

# HousingEditorGetSelectedFurnitureYAxisRotationOffset

Returns the Y-axis rotation offset in radians for the currently selected furniture item.

## Signature

```lua
HousingEditorGetSelectedFurnitureYAxisRotationOffset()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| yAxisRotationOffsetRadians | number | The Y-axis rotation offset in radians for the selected furniture. |

## Example

```lua
local yaw = 0
yaw = yaw - HousingEditorGetSelectedFurnitureYAxisRotationOffset()
