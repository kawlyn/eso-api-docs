+++
title = "HousingEditorRequestChangePositionAndOrientation"
api_version = "101051"
category = "General"
+++

# HousingEditorRequestChangePositionAndOrientation

Requests a change in the position and orientation of a furniture item in the housing editor.

## Signature

```lua
HousingEditorRequestChangePositionAndOrientation(*id64* _furnitureId_, *integer* _worldX_, *integer* _worldY_, *integer* _worldZ_, *number* _pitchRadians_, *number* _yawRadians_, *number* _rollRadians_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The unique identifier of the furniture item. |
| worldX | integer | The world X coordinate. |
| worldY | integer | The world Y coordinate. |
| worldZ | integer | The world Z coordinate. |
| pitchRadians | number | The pitch angle in radians. |
| yawRadians | number | The yaw angle in radians. |
| rollRadians | number | The roll angle in radians. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | The result of the request. |

## Example

No examples found in call sites.
