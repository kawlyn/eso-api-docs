+++
title = "GetGuildMotD"
api_version = "101051"
category = "Guilds"
+++

# GetGuildMotD

Retrieves the message of the day for a specific guild.

## Signature

```lua
GetGuildMotD(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| motd | string | The message of the day text for the specified guild. |

## Example

```lua
local motd = GetGuildMotD(guildId)
