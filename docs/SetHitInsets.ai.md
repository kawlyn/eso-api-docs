+++
title = "SetHitInsets"
api_version = "101051"
category = "General"
+++

# SetHitInsets

Sets the hit insets for a control, defining the area where the control can be interacted with.

## Signature

```lua
SetHitInsets(layout_measurement left, layout_measurement top, layout_measurement right, layout_measurement bottom)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| left | layout_measurement | None |
| top | layout_measurement | None |
| right | layout_measurement | None |
| bottom | layout_measurement | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
control:SetHitInsets(0, 0, 0, 0)
