+++
title = "SetOffsets"
api_version = "101051"
category = "General"
+++

# SetOffsets

Sets the horizontal, vertical, and depth offsets for an anchor object.

## Signature

```lua
SetOffsets(layout_measurement startX, layout_measurement startY, layout_measurement startZ, layout_measurement endX, layout_measurement endY, layout_measurement endZ)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| startX | layout_measurement | The horizontal offset. |
| startY | layout_measurement | The vertical offset. |
| startZ | layout_measurement | The depth offset. |
| endX | layout_measurement | The horizontal offset. |
| endY | layout_measurement | The vertical offset. |
| endZ | layout_measurement | The depth offset. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local scaledAnchor = ZO_Anchor:New(control.baseAnchor)
scaledAnchor:SetOffsets(scaledOffsetX, scaledOffsetY)
scaledAnchor:Set(control)
