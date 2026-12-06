+++
title = "SetAddressMode"
api_version = "101051"
category = "General"
+++

# SetAddressMode

Sets the texture addressing mode for a control.

## Signature

```lua
SetAddressMode([TextureAddressMode|#TextureAddressMode] addressMode)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| addressMode | TextureAddressMode | Sets the texture addressing mode for the control. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
control:SetAddressMode(TEX_MODE_CLAMP)
