+++
title = "GetGuildHeaderMessageAttribute"
api_version = "101051"
category = "Guilds"
+++

# GetGuildHeaderMessageAttribute

Retrieves the header message string for a specific guild.

## Signature

```lua
GetGuildHeaderMessageAttribute(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| headerMessage | string | The header message string for the guild. |

## Example

```lua
[GUILD_META_DATA_ATTRIBUTE_HEADER_MESSAGE] = function(guildData) guildData.headerMessage = GetGuildHeaderMessageAttribute(guildData.guildId) end
