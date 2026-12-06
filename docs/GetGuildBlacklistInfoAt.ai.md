+++
title = "GetGuildBlacklistInfoAt"
api_version = "101051"
category = "Guilds"
+++

# GetGuildBlacklistInfoAt

Retrieves the account name and note for a specific blacklist entry in a guild.

## Signature

```lua
GetGuildBlacklistInfoAt(integer guildId, luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| index | luaindex | The index of the blacklist entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| accountName | string | The account name of the blacklisted player. |
| note | string | The note associated with the blacklist entry. |

## Example

```lua
local guildId = 12345
local index = 1
local accountName, note = GetGuildBlacklistInfoAt(guildId, index)
print(accountName, note)
