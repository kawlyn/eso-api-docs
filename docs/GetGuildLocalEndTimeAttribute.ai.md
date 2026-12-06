+++
title = "GetGuildLocalEndTimeAttribute"
api_version = "101051"
category = "Guilds"
+++

# GetGuildLocalEndTimeAttribute

Returns the local end time hour for a specific guild.

## Signature

```lua
GetGuildLocalEndTimeAttribute(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| localEndTimeHour | integer | The local end time hour for the guild. |

## Example

```lua
local endTime = GetGuildLocalEndTimeAttribute(guildId)
