+++
title = "GetHeraldryGuildFinderBackgroundCategoryIcon"
api_version = "101051"
category = "Guilds"
+++

# GetHeraldryGuildFinderBackgroundCategoryIcon

Retrieves the texture path for the icon representing a background category in the Guild Finder interface.

## Signature

```lua
GetHeraldryGuildFinderBackgroundCategoryIcon(*luaindex* _categoryIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryIndex | luaindex | The index of the background category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The path to the texture file for the category icon. |

## Example

```lua
local bgCategoryIconPath = GetHeraldryGuildFinderBackgroundCategoryIcon(bgCategory)
