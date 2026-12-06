+++
title = "SetTransformOffsetY"
api_version = "101051"
category = "General"
+++

# SetTransformOffsetY

Sets the vertical offset of a control's transform.

## Signature

```lua
SetTransformOffsetY(layout_measurement y)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| y | layout_measurement | Vertical offset value for the control's transform. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local offsetY = 10
control.targetControl:SetTransformOffsetY(offsetY)
