+++
title = "GetCollectibleCategoryKeyboardIcons"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleCategoryKeyboardIcons

Returns the texture names for the keyboard icons of a collectible category.

## Signature

```lua
GetCollectibleCategoryKeyboardIcons(luaindex topLevelIndex, luaindex:nilable subCategoryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| topLevelIndex | luaindex | The index of the collectible category. |
| subCategoryIndex | luaindex:nilable | The index of the collectible subcategory. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| normalIcon | textureName | The texture name for the normal state. |
| pressedIcon | textureName | The texture name for the pressed state. |
| mouseoverIcon | textureName | The texture name for the mouseover state. |
| disabledIcon | textureName | The texture name for the disabled state. |

## Example

```lua
local normalIcon, pressedIcon, mouseoverIcon, disabledIcon = GetCollectibleCategoryKeyboardIcons(categoryIndex, subcategoryIndex)
