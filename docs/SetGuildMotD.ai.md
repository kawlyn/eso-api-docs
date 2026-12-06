+++
title = "SetGuildMotD"
api_version = "101051"
category = "Guilds"
+++

# SetGuildMotD

Sets the message of the day text for a specified guild.

## Signature

```lua
SetGuildMotD(integer guildId, string motd)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| motd | string | The new message of the day text. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local guildId = 1
local motd = "Welcome to the guild."
SetGuildMotD(guildId, motd)
