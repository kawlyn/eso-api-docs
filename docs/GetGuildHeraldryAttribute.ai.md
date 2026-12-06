+++
title = "GetGuildHeraldryAttribute"
api_version = "101051"
category = "Guilds"
+++

# GetGuildHeraldryAttribute

Returns the heraldry attributes, including background and crest details, for a specific guild.

## Signature

```lua
GetGuildHeraldryAttribute(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| backgroundCategoryIndex | luaindex | The category index of the guild's background. |
| backgroundStyleIndex | luaindex | The style index of the guild's background. |
| backgroundPrimaryColorIndex | luaindex | The primary color index of the guild's background. |
| backgroundSecondaryColorIndex | luaindex | The secondary color index of the guild's background. |
| crestCategoryIndex | luaindex | The category index of the guild's crest. |
| crestStyleIndex | luaindex | The style index of the guild's crest. |
| crestColorIndex | luaindex | The color index of the guild's crest. |

## Example

```lua
local bgCategory, bgStyle, bgPrimary, bgSecondary, crestCategory, crestStyle, crestColor = GetGuildHeraldryAttribute(guildId)
