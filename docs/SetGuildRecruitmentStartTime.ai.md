+++
title = "SetGuildRecruitmentStartTime"
api_version = "101051"
category = "Guilds"
+++

# SetGuildRecruitmentStartTime

Sets the start time for a guild's recruitment period.

## Signature

```lua
SetGuildRecruitmentStartTime(*integer* _guildId_, *integer* _startTimeHours_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| startTimeHours | integer | The start time in hours. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGuildRecruitmentStartTime(1, 9)
