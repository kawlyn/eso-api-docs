+++
title = "GuildUninvite"
api_version = "101051"
category = "Guilds"
+++

# GuildUninvite

Removes a member from a guild using the specified guild ID and member display name.

## Signature

```lua
GuildUninvite(*integer* _guildId_, *string* _displayName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| displayName | string | The display name of the member to remove. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
GuildUninvite(dialog.data.guildId, dialog.data.displayName)
