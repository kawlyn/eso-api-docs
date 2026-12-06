+++
title = "GetGuildMinimumCPAttribute"
api_version = "101051"
category = "Guilds"
+++

# GetGuildMinimumCPAttribute

Retrieves the minimum Champion Point requirement for a guild.

## Signature

```lua
GetGuildMinimumCPAttribute(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| minimumCP | integer | The minimum Champion Point requirement for the guild. |

## Example

```lua
local guildId = 12345
local minimumCP = GetGuildMinimumCPAttribute(guildId)
