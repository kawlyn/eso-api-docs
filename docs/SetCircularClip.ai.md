+++
title = "SetCircularClip"
api_version = "101051"
category = "General"
+++

# SetCircularClip

Sets the clipping region to a circle defined by a center point and radius.

## Signature

```lua
SetCircularClip(number centerX, number centerY, number radius)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| centerX | number | The X coordinate of the circle's center. |
| centerY | number | The Y coordinate of the circle's center. |
| radius | number | The radius of the circle. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local centerX, centerY = 100, 100
local radius = 50
self:SetCircularClip(centerX, centerY, radius)
