+++
title = "GetAntiquityCategoryKeyboardIcons"
api_version = "101051"
category = "General"
+++

# GetAntiquityCategoryKeyboardIcons

Returns the texture names for the keyboard icons (normal, pressed, and mouseover) for a specific antiquity category.

## Signature

```lua
GetAntiquityCategoryKeyboardIcons(integer antiquityCategoryId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityCategoryId | integer | The ID of the antiquity category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unpressedButtonIcon | textureName | The texture name for the normal (unpressed) keyboard icon. |
| pressedButtonIcon | textureName | The texture name for the pressed keyboard icon. |
| mouseoverButtonIcon | textureName | The texture name for the mouseover keyboard icon. |

## Example

```lua
local keyboardNormalIcon, keyboardPressedIcon, keyboardMousedOverIcon = GetAntiquityCategoryKeyboardIcons(antiquityCategoryId)
self:SetKeyboardIcons(keyboardNormalIcon, keyboardPressedIcon, keyboardMousedOverIcon)
