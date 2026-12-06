+++
title = "GetCollectibleCategoryGamepadIcon"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleCategoryGamepadIcon

Returns the texture name for the icon of a collectible category in the Gamepad UI.

## Signature

```lua
GetCollectibleCategoryGamepadIcon(luaindex topLevelIndex, luaindex:nilable subCategoryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| topLevelIndex | luaindex | The index of the collectible category. |
| subCategoryIndex | luaindex:nilable | The index of the subcategory, or nil. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| gamepadIcon | textureName | The texture name for the icon. |

## Example

```lua
local icon = GetCollectibleCategoryGamepadIcon(categoryIndex, subcategoryIndex)
