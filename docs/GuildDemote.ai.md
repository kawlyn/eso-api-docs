+++
title = "GuildDemote"
api_version = "101051"
category = "Guilds"
+++

# GuildDemote

Demotes a player in a guild roster by their display name.

## Signature

```lua
GuildDemote(*integer* _guildId_, *string* _displayName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| displayName | string | The display name of the player to demote. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
GuildDemote(12345, "PlayerName")
