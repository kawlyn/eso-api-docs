+++
title = "GetGuildName"
api_version = "101051"
category = "Guilds"
+++

# GetGuildName

Retrieves the name of a guild based on the provided guild ID.

## Signature

```lua
GetGuildName(integer guildId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the guild. |

## Example

```lua
local guildId = 12345
local guildName = GetGuildName(guildId)
print("Guild name is: " .. guildName)
