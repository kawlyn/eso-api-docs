+++
title = "SetSurfaceHidden"
api_version = "101051"
category = "General"
+++

# SetSurfaceHidden

Sets the visibility state of a specific surface on a control.

## Signature

```lua
SetSurfaceHidden(luaindex surfaceIndex, bool hidden)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| surfaceIndex | luaindex | The index of the surface to hide or show. |
| hidden | bool | `true` to hide the surface, `false` to show it. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
self.textureComposite:SetSurfaceHidden(ZO_SCRYING_HEX_TYPE_SURFACE, false)
