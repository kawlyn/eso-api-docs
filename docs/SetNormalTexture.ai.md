+++
title = "SetNormalTexture"
api_version = "101051"
category = "General"
+++

# SetNormalTexture

Sets the normal texture for a control.

## Signature

```lua
SetNormalTexture(*string* _textureFilename_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| textureFilename | string | Sets the texture file to display when the control is in its normal state. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local button = CreateControlFromVirtual("MyButton", parent, "ZO_Button")
button:SetNormalTexture("EsoUI/Art/Buttons/round_button_up.dds")
