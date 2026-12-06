+++
title = "GetHeraldryGuildFinderBackgroundStyleIcon"
api_version = "101051"
category = "Guilds"
+++

# GetHeraldryGuildFinderBackgroundStyleIcon

Returns the texture path for the background style icon used in the Guild Finder based on the provided category and style indices.

## Signature

```lua
GetHeraldryGuildFinderBackgroundStyleIcon(luaindex categoryIndex, luaindex styleIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryIndex | luaindex | The index of the background category. |
| styleIndex | luaindex | The index of the background style. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The texture path for the background style icon. |

## Example

```lua
local bgStyleIconPath = GetHeraldryGuildFinderBackgroundStyleIcon(bgCategory, bgStyle)
