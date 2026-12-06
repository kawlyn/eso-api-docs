+++
title = "SetDisabledPressedTexture"
api_version = "101051"
category = "General"
+++

# SetDisabledPressedTexture

Sets the texture displayed when a control is disabled and pressed.

## Signature

```lua
SetDisabledPressedTexture(string textureFilename)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| textureFilename | string | The filename of the texture to set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local control = GetControl(1, "MyButton")
control:SetDisabledPressedTexture("EsoUI/Art/MyTexture.dds")
