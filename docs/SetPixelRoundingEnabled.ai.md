+++
title = "SetPixelRoundingEnabled"
api_version = "101051"
category = "General"
+++

# SetPixelRoundingEnabled

Enables or disables pixel rounding for a texture control.

## Signature

```lua
SetPixelRoundingEnabled(*bool* _pixelRoundingEnabled_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| pixelRoundingEnabled | bool | Enables or disables pixel rounding for the texture control. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local texture = GetControl("MyControl", "MyTexture")
texture:SetPixelRoundingEnabled(false)
