+++
title = "GetGuildRecruitmentStartTime"
api_version = "101051"
category = "Guilds"
+++

# GetGuildRecruitmentStartTime

Returns the start hour of the recruitment period for a specific guild.

## Signature

```lua
GetGuildRecruitmentStartTime(integer guildId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| localStartTimeHours | integer | The start hour of the recruitment period. |

## Example

```lua
local startTime = GetGuildRecruitmentStartTime(guildId)
