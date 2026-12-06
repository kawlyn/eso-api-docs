+++
title = "Convert3DLocalPositionToWorldPosition"
api_version = "101051"
category = "General"
+++

# Convert3DLocalPositionToWorldPosition

Converts a 3D local position relative to a control into a 3D world position.

## Signature

```lua
Convert3DLocalPositionToWorldPosition(*number* _localX_, *number* _localY_, *number* _localZ_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| localX | number | The local X coordinate. |
| localY | number | The local Y coordinate. |
| localZ | number | The local Z coordinate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| worldX | number | The resulting world X coordinate. |
| worldY | number | The resulting world Y coordinate. |
| worldZ | number | The resulting world Z coordinate. |

## Example

```lua
local worldX, worldY, worldZ = control:Convert3DLocalPositionToWorldPosition(10, 20, 30)
