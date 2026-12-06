+++
title = "GetGuildLocalStartTimeAttribute"
api_version = "101051"
category = "Guilds"
+++

# GetGuildLocalStartTimeAttribute

Returns the local start time hour for a specific guild.

## Signature

```lua
GetGuildLocalStartTimeAttribute(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| localStartTimeHour | integer | The local start time hour of the guild. |

## Example

```lua
local startTime = GetGuildLocalStartTimeAttribute(12345)
