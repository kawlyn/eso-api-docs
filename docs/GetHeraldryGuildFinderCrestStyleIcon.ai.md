+++
title = "GetHeraldryGuildFinderCrestStyleIcon"
api_version = "101051"
category = "Guilds"
+++

# GetHeraldryGuildFinderCrestStyleIcon

Returns the texture path for a guild crest style icon in the Guild Finder UI based on the provided category and style indices.

## Signature

```lua
GetHeraldryGuildFinderCrestStyleIcon(luaindex categoryIndex, luaindex styleIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryIndex | luaindex | The index of the heraldry category. |
| styleIndex | luaindex | The index of the heraldry style. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The texture path for the crest style icon. |

## Example

```lua
local crestIconPath = GetHeraldryGuildFinderCrestStyleIcon(crestCategoryIndex, crestStyleIndex)
