+++
title = "GetFurnitureCategoryKeyboardIcons"
api_version = "101051"
category = "General"
+++

# GetFurnitureCategoryKeyboardIcons

Returns the texture paths for the normal, pressed, and mouseover states of keyboard icons for a specific furniture category.

## Signature

```lua
GetFurnitureCategoryKeyboardIcons(*integer* _furnitureCategoryId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureCategoryId | integer | The ID of the furniture category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| normalIcon | textureName | The texture path for the normal state. |
| pressedIcon | textureName | The texture path for the pressed state. |
| mouseoverIcon | textureName | The texture path for the mouseover state. |

## Example

```lua
local normalIcon, pressedIcon, mouseoverIcon = GetFurnitureCategoryKeyboardIcons(123)
