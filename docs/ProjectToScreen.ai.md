+++
title = "ProjectToScreen"
api_version = "101051"
category = "General"
+++

# ProjectToScreen

Projects a point defined by normalized coordinates (0.0 to 1.0) relative to the control's size to screen coordinates.

## Signature

```lua
ProjectToScreen(number normalizedX, number normalizedY)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedX | number | The normalized X coordinate (0.0 to 1.0) relative to the control's width. |
| normalizedY | number | The normalized Y coordinate (0.0 to 1.0) relative to the control's height. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| screenX | number | The resulting screen X coordinate. |
| screenY | number | The resulting screen Y coordinate. |

## Example

```lua
local screenX, screenY = self.control:ProjectToScreen(0.5, 0.5)
