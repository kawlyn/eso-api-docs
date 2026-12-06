+++
title = "GetGuildDescription"
api_version = "101051"
category = "Guilds"
+++

# GetGuildDescription

Returns the description text of the specified guild.

## Signature

```lua
GetGuildDescription(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description text of the guild. |

## Example

```lua
local guildId = 1
local description = GetGuildDescription(guildId)
print(description)
