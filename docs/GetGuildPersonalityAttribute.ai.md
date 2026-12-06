+++
title = "GetGuildPersonalityAttribute"
api_version = "101051"
category = "Guilds"
+++

# GetGuildPersonalityAttribute

Returns the personality attribute value of a guild.

## Signature

```lua
GetGuildPersonalityAttribute(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| personality | [#GuildPersonalityAttributeValue] | The personality attribute value of the guild. |

## Example

```lua
local guildData = {}
guildData.personality = GetGuildPersonalityAttribute(guildId)
