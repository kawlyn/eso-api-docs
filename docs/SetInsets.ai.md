+++
title = "SetInsets"
api_version = "101051"
category = "General"
+++

# SetInsets

Sets the inset values for a specific surface control.

## Signature

```lua
SetInsets(luaindex surfaceIndex, number left, number right, number top, number bottom)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| surfaceIndex | luaindex | The index of the surface to modify. |
| left | number | The left inset value. |
| right | number | The right inset value. |
| top | number | The top inset value. |
| bottom | number | The bottom inset value. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local bg = self:GetNamedChild("BG")
bg:SetInsets(10, 10, 10, 10)
