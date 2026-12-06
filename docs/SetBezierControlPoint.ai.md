+++
title = "SetBezierControlPoint"
api_version = "101051"
category = "General"
+++

# SetBezierControlPoint

Sets a specific control point for a Bezier curve animation on an animation timeline.

## Signature

```lua
SetBezierControlPoint(luaindex index, number x, number y, number z)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The control point index (1 or 2). |
| x | number | The X coordinate. |
| y | number | The Y coordinate. |
| z | number | The Z coordinate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local animation = animationTimeline:GetAnimation(1)
animation:SetBezierControlPoint(1, 100, 100, 0)
animation:SetBezierControlPoint(2, 200, 200, 0)
