+++
title = "SetColorWheelThumbTextureControl"
api_version = "101051"
category = "General"
+++

# SetColorWheelThumbTextureControl

Sets the texture control used for the color wheel thumb on a color picker control.

## Signature

```lua
SetColorWheelThumbTextureControl(*object* _textureControl_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| textureControl | object | The texture control to use for the color wheel thumb. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
self.colorSelect:SetColorWheelThumbTextureControl(self.colorSelectThumb)
