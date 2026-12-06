+++
title = "SetMouseOverTexture"
api_version = "101051"
category = "General"
+++

# SetMouseOverTexture

Sets the texture displayed when the mouse cursor hovers over the control.

## Signature

```lua
SetMouseOverTexture(*string* _textureFilename_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| textureFilename | string | The filename of the texture to display when the mouse hovers over the control. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
control:SetMouseOverTexture("EsoUI/Art/ChallengeDifficulty/challengeDifficulty_normal_over.dds")
