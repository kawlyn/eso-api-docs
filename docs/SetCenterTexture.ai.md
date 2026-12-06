+++
title = "SetCenterTexture"
api_version = "101051"
category = "General"
+++

# SetCenterTexture

Sets the center texture of a control.

## Signature

```lua
SetCenterTexture(string textureFile)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| textureFile | string | The path to the texture file. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ZO_MenuBG:SetCenterTexture(info.backdropCenter)
