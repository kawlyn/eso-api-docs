+++
title = "SetPressedTexture"
api_version = "101051"
category = "General"
+++

# SetPressedTexture

Sets the texture displayed on a control when it is pressed.

## Signature

```lua
SetPressedTexture(*string* _textureFilename_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| textureFilename | string | The filename of the texture to display when the control is pressed. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
buttonControl:SetPressedTexture("MyPressedTexture.dds")
