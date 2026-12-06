+++
title = "CalculateCubicBezierEase"
api_version = "101051"
category = "General"
+++

# CalculateCubicBezierEase

Calculates a value on a cubic Bezier curve defined by control points and a progress value.

## Signature

```lua
*CalculateCubicBezierEase(*number* _progress_, *number* _x1_, *number* _y1_, *number* _x2_, *number* _y2_)*
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| progress | number | The progress value (0.0 to 1.0). |
| x1 | number | The x-coordinate of the first control point. |
| y1 | number | The y-coordinate of the first control point. |
| x2 | number | The x-coordinate of the second control point. |
| y2 | number | The y-coordinate of the second control point. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | number | The calculated easing value. |

## Example

```lua
local result = CalculateCubicBezierEase(0.5, 0.31, 1.36, 0.83, 1.2)
