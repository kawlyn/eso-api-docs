+++
title = "SetFadeGradient"
api_version = "101051"
category = "General"
+++

# SetFadeGradient

Sets the direction and length of a specific gradient slot on a control.

## Signature

```lua
SetFadeGradient(luaindex gradientIndex, number normalX, number normalY, number gradientLength)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| gradientIndex | luaindex | The index of the gradient slot to modify. |
| normalX | number | The X component of the normal vector. |
| normalY | number | The Y component of the normal vector. |
| gradientLength | number | The length of the gradient. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
scroll:SetFadeGradient(1, 0, 1, topFadeDistance * scroll:GetScale())
