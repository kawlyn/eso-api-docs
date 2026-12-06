+++
title = "SetSurfaceAlpha"
api_version = "101051"
category = "General"
+++

# SetSurfaceAlpha

Sets the transparency level of a specific surface layer on a control.

## Signature

```lua
SetSurfaceAlpha(luaindex surfaceIndex, number a)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| surfaceIndex | luaindex | The index of the surface layer to modify. |
| a | number | The alpha value to apply (0.0 to 1.0). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
control:SetSurfaceAlpha(1, 0.5)
