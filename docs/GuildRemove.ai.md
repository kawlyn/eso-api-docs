+++
title = "GuildRemove"
api_version = "101051"
category = "Guilds"
+++

# GuildRemove

Removes a guild from the player's blacklist or list of ignored guilds.

## Signature

```lua
GuildRemove(guildId, displayName)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to remove. |
| displayName | string | The display name of the guild to remove. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
GuildRemove(dialog.data.guildId, dialog.data.displayName)
