+++
title = "GetAchievementCategoryGamepadIcon"
api_version = "101051"
category = "General"
+++

# GetAchievementCategoryGamepadIcon

Returns the texture name for the icon associated with a specific achievement category on the gamepad interface.

## Signature

```lua
GetAchievementCategoryGamepadIcon(luaindex categoryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryIndex | luaindex | The index of the achievement category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| gamepadIcon | textureName | The texture name for the category icon. |

## Example

```lua
local gamepadIcon = GetAchievementCategoryGamepadIcon(categoryIndex)
