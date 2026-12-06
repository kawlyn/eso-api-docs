+++
title = "GetItemSetCollectionCategoryKeyboardIcons"
api_version = "101051"
category = "General"
+++

# GetItemSetCollectionCategoryKeyboardIcons

Returns the texture names for the keyboard icons of an item set collection category.

## Signature

```lua
GetItemSetCollectionCategoryKeyboardIcons(integer categoryId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryId | integer | The ID of the item set collection category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unpressedButtonIcon | textureName | The texture name for the unpressed button state. |
| pressedButtonIcon | textureName | The texture name for the pressed button state. |
| mouseoverButtonIcon | textureName | The texture name for the mouseover button state. |

## Example

```lua
local categoryId = 1
local unpressedButtonIcon, pressedButtonIcon, mouseoverButtonIcon = GetItemSetCollectionCategoryKeyboardIcons(categoryId)
