+++
title = "SetTransformOffset"
api_version = "101051"
category = "General"
+++

# SetTransformOffset

Sets the offset of a control in screen space.

## Signature

```lua
SetTransformOffset(layout_measurement x, layout_measurement y, layout_measurement z)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| x | layout_measurement | Sets the offset on the X axis. |
| y | layout_measurement | Sets the offset on the Y axis. |
| z | layout_measurement | Sets the offset on the Z axis. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
self.confirmButton:SetTransformOffset(0, 0, 0)
