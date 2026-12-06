+++
title = "GetAchievementCategoryKeyboardIcons"
api_version = "101051"
category = "General"
+++

# GetAchievementCategoryKeyboardIcons

Returns the texture names for the normal, pressed, and mouseover icons of a specific achievement category index.

## Signature

```lua
GetAchievementCategoryKeyboardIcons(*luaindex* _categoryIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryIndex | luaindex | (No description provided in call sites) |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| normalIcon | textureName | The texture name for the normal state icon. |
| pressedIcon | textureName | The texture name for the pressed state icon. |
| mouseoverIcon | textureName | The texture name for the mouseover state icon. |

## Example

```lua
local normalIcon, pressedIcon, mouseoverIcon = GetAchievementCategoryKeyboardIcons(categoryIndex)
