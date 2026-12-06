+++
title = "GetScreenRect"
api_version = "101051"
category = "General"
+++

# GetScreenRect

Returns the screen coordinates of a control's bounding box.

## Signature

```lua
GetScreenRect()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| left | number | The left edge of the control's screen rectangle. |
| top | number | The top edge of the control's screen rectangle. |
| right | number | The right edge of the control's screen rectangle. |
| bottom | number | The bottom edge of the control's screen rectangle. |

## Example

```lua
local left, top, right, bottom = control:GetScreenRect()
local width = right - left
local height = bottom - top
