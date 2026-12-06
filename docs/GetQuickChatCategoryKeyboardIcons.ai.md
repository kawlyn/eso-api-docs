+++
title = "GetQuickChatCategoryKeyboardIcons"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# GetQuickChatCategoryKeyboardIcons

Returns the texture names for keyboard icons representing quick chat categories in unpressed, pressed, and mouseover states.

## Signature

```lua
GetQuickChatCategoryKeyboardIcons()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unpressedButtonIcon | textureName | The texture name for the unpressed button icon. |
| pressedButtonIcon | textureName | The texture name for the pressed button icon. |
| mouseoverButtonIcon | textureName | The texture name for the mouseover button icon. |

## Example

```lua
local quickChatUpIcon, quickChatDownIcon, quickChatOverIcon = GetQuickChatCategoryKeyboardIcons()
