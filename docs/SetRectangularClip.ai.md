+++
title = "SetRectangularClip"
api_version = "101051"
category = "General"
+++

# SetRectangularClip

Sets the rectangular clipping region for a control.

## Signature

```lua
SetRectangularClip(*number* _left_, *number* _top_, *number* _right_, *number* _bottom_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| left | number | The left coordinate of the rectangle. |
| top | number | The top coordinate of the rectangle. |
| right | number | The right coordinate of the rectangle. |
| bottom | number | The bottom coordinate of the rectangle. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
myControl:SetRectangularClip(10, 10, 100, 100)
