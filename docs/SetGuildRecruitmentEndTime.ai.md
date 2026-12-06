+++
title = "SetGuildRecruitmentEndTime"
api_version = "101051"
category = "Guilds"
+++

# SetGuildRecruitmentEndTime

Sets the end time for guild recruitment based on the provided hours.

## Signature

```lua
SetGuildRecruitmentEndTime(*integer* _guildId_, *integer* _endTimeHours_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| endTimeHours | integer | The end time in hours. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGuildRecruitmentEndTime(guildId, endTimeHours)
