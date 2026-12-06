+++
title = "GetGuildAlliance"
api_version = "101051"
category = "Guilds"
+++

# GetGuildAlliance

Returns the alliance of the specified guild.

## Signature

```lua
GetGuildAlliance(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| alliance | Alliance | The alliance of the guild. |

## Example

```lua
local guildId = 1
local alliance = GetGuildAlliance(guildId)
local icon = ZO_GetLargeAllianceSymbolIcon(alliance)
