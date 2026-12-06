+++
title = "SetSurfaceScale"
api_version = "101051"
category = "General"
+++

# SetSurfaceScale

Applies a scaling factor to a specific surface layer of a control.

## Signature

```lua
SetSurfaceScale(luaindex surfaceIndex, number scale)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| surfaceIndex | luaindex | The layer index of the surface to scale. |
| scale | number | The scaling factor to apply. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
control:SetSurfaceScale(1, 0.5)
