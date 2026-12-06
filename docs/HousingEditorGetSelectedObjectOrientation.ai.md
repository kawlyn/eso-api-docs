+++
title = "HousingEditorGetSelectedObjectOrientation"
api_version = "101051"
category = "General"
+++

# HousingEditorGetSelectedObjectOrientation

Returns the pitch, yaw, and roll angles of the currently selected housing object in radians.

## Signature

```lua
HousingEditorGetSelectedObjectOrientation()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pitchRadians | number | The pitch angle of the selected object in radians. |
| yawRadians | number | The yaw angle of the selected object in radians. |
| rollRadians | number | The roll angle of the selected object in radians. |

## Example

```lua
local pitch, yaw, roll = HousingEditorGetSelectedObjectOrientation()
