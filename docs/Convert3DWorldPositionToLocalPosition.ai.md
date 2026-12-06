+++
title = "Convert3DWorldPositionToLocalPosition"
api_version = "101051"
category = "General"
+++

# Convert3DWorldPositionToLocalPosition

Converts a 3D world position to a local position relative to the control's coordinate system.

## Signature

```lua
Convert3DWorldPositionToLocalPosition(number worldX, number worldY, number worldZ)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| worldX | number | The world X coordinate. |
| worldY | number | The world Y coordinate. |
| worldZ | number | The world Z coordinate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| localX | number | The local X coordinate. |
| localY | number | The local Y coordinate. |
| localZ | number | The local Z coordinate. |

## Example

```lua
localX, localY, localZ = control:Convert3DWorldPositionToLocalPosition(100, 200, 300)
