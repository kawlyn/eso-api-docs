+++
title = "GetGuildRecruitmentEndTime"
api_version = "101051"
category = "Guilds"
+++

# GetGuildRecruitmentEndTime

Retrieves the end hour of the recruitment period for a specific guild.

## Signature

```lua
GetGuildRecruitmentEndTime(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| localEndTimeHours | integer | The end hour of the recruitment period. |

## Example

```lua
local guildId = 12345
self.currentData.endTimeHour = GetGuildRecruitmentEndTime(guildId)
