+++
title = "AddToGuildBlacklistByDisplayName"
api_version = "101051"
category = "Guilds"
+++

# AddToGuildBlacklistByDisplayName

Adds a player to a guild's blacklist using their display name and an optional note.

## Signature

```lua
AddToGuildBlacklistByDisplayName(*integer* _guildId_, *string* _displayName_, *string* _note_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| displayName | string | The display name of the player to blacklist. |
| note | string | An optional note associated with the blacklist entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | GuildBlacklistResponse | A `GuildBlacklistResponse` indicating the success or failure of the operation. |

## Example

```lua
local guildId = 12345
local displayName = "PlayerName"
local note = "Spamming chat"
local blacklistResult = AddToGuildBlacklistByDisplayName(guildId, displayName, note)
