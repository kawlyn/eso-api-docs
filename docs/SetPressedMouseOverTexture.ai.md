+++
title = "SetPressedMouseOverTexture"
api_version = "101051"
category = "General"
+++

# SetPressedMouseOverTexture

Sets the texture displayed when the mouse is over the control and it is pressed.

## Signature

```lua
SetPressedMouseOverTexture(string textureFilename)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| textureFilename | string | The filename of the texture to display. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local control = GetControl(1, "MyButton")
control:SetPressedMouseOverTexture("EsoUI/Art/MyButton/myButton_pressed_over.dds")
