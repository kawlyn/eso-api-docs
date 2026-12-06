+++
title = "GetEmoteCategoryKeyboardIcons"
api_version = "101051"
category = "General"
+++

# GetEmoteCategoryKeyboardIcons

Returns the texture names for the unpressed, pressed, and mouseover keyboard icons for a specific emote category.

## Signature

```lua
GetEmoteCategoryKeyboardIcons(*[EmoteCategory|#EmoteCategory]* _category_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| category | [EmoteCategory|#EmoteCategory] | The emote category to get icons for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unpressedButtonIcon | textureName | The texture name for the unpressed button icon. |
| pressedButtonIcon | textureName | The texture name for the pressed button icon. |
| mouseoverButtonIcon | textureName | The texture name for the mouseover button icon. |

## Example

```lua
local unpressed, pressed, mouseover = GetEmoteCategoryKeyboardIcons(EmoteCategory.Combat)
