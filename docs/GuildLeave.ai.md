+++
title = "GuildLeave"
api_version = "101051"
category = "Guilds"
+++

# GuildLeave

Leaves the specified guild.

## Signature

```lua
GuildLeave(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to leave. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
GuildLeave(dialog.data.guildId)
