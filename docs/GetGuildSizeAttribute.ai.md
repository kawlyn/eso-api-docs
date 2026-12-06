+++
title = "GetGuildSizeAttribute"
api_version = "101051"
category = "Guilds"
+++

# GetGuildSizeAttribute

Returns the number of members in a guild specified by its ID.

## Signature

```lua
GetGuildSizeAttribute(integer guildId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| guildSize | integer | The number of members in the guild. |

## Example

```lua
local guildSize = GetGuildSizeAttribute(guildId)
