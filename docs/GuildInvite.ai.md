+++
title = "GuildInvite"
api_version = "101051"
category = "Guilds"
+++

# GuildInvite

Sends an invitation to a player to join a specific guild.

## Signature

```lua
GuildInvite(*integer* _guildId_, *string* _displayName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to invite the player to. |
| displayName | string | The display name of the player to invite. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| inviteSent | bool | True if the invite was sent, false otherwise. |

## Example

```lua
GuildInvite(12345, "PlayerName")
