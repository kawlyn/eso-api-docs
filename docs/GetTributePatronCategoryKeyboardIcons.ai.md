+++
title = "GetTributePatronCategoryKeyboardIcons"
api_version = "101051"
category = "General"
+++

# GetTributePatronCategoryKeyboardIcons

Returns the texture names for the unpressed, pressed, and mouseover keyboard icons for a specific tribute patron category.

## Signature

```lua
GetTributePatronCategoryKeyboardIcons(*integer* _categoryId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryId | integer | The ID of the tribute patron category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unpressedButtonIcon | textureName | The texture name for the unpressed button icon. |
| pressedButtonIcon | textureName | The texture name for the pressed button icon. |
| mouseoverButtonIcon | textureName | The texture name for the mouseover button icon. |

## Example

```lua
local unpressed, pressed, mouseover = GetTributePatronCategoryKeyboardIcons(1)
