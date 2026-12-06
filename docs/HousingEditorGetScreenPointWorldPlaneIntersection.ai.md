+++
title = "HousingEditorGetScreenPointWorldPlaneIntersection"
api_version = "101051"
category = "General"
+++

# HousingEditorGetScreenPointWorldPlaneIntersection

Calculates the world-space intersection point of a screen coordinate with a plane defined by three world-space points.

## Signature

```lua
HousingEditorGetScreenPointWorldPlaneIntersection(*integer* _aScreenX_, *integer* _aScreenY_, *integer* _aWorldX1_, *integer* _aWorldY1_, *integer* _aWorldZ1_, *integer* _aWorldX2_, *integer* _aWorldY2_, *integer* _aWorldZ2_, *integer* _aWorldX3_, *integer* _aWorldY3_, *integer* _aWorldZ3_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| aScreenX | integer | The screen X coordinate. |
| aScreenY | integer | The screen Y coordinate. |
| aWorldX1 | integer | The X coordinate of the first point defining the plane. |
| aWorldY1 | integer | The Y coordinate of the first point defining the plane. |
| aWorldZ1 | integer | The Z coordinate of the first point defining the plane. |
| aWorldX2 | integer | The X coordinate of the second point defining the plane. |
| aWorldY2 | integer | The Y coordinate of the second point defining the plane. |
| aWorldZ2 | integer | The Z coordinate of the second point defining the plane. |
| aWorldX3 | integer | The X coordinate of the third point defining the plane. |
| aWorldY3 | integer | The Y coordinate of the third point defining the plane. |
| aWorldZ3 | integer | The Z coordinate of the third point defining the plane. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| aWorldX | integer | The resulting world X coordinate of the intersection. |
| aWorldY | integer | The resulting world Y coordinate of the intersection. |
| aWorldZ | integer | The resulting world Z coordinate of the intersection. |

## Example

```lua
local mouseX, mouseY = 100, 100
local range = { x1 = 0, y1 = 0, z1 = 0, x2 = 1, y2 = 0, z2 = 0, x3 = 0, y3 = 1, z3 = 0 }
local targetX, targetY, targetZ = HousingEditorGetScreenPointWorldPlaneIntersection(mouseX, mouseY, range.x1, range.y1, range.z1, range.x2, range.y2, range.z2, range.x3, range.y3, range.z3)
