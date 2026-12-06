+++
title = "GetGuildId"
api_version = "101051"
category = "Guilds"
+++

# GetGuildId

Returns the unique ID of a guild based on the provided index.

## Signature

```lua
GetGuildId(luaindex guildIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildIndex | luaindex | The index of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The unique ID of the guild. |

## Example

```lua
local guildId = GetGuildId(1)
