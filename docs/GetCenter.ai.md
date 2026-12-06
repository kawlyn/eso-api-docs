+++
title = "GetCenter"
api_version = "101051"
category = "General"
+++

# GetCenter

Returns the X and Y coordinates of the center of the control.

## Signature

```lua
GetCenter()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| centerX | number | The X coordinate of the center. |
| centerY | number | The Y coordinate of the center. |

## Example

```lua
local screenCenterX, screenCenterY = GuiRoot:GetCenter()
