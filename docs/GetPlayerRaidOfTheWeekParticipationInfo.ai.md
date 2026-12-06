+++
title = "GetPlayerRaidOfTheWeekParticipationInfo"
api_version = "101051"
category = "General"
+++

# GetPlayerRaidOfTheWeekParticipationInfo

Retrieves participation status for the current week's raid based on the provided category.

## Signature

```lua
GetPlayerRaidOfTheWeekParticipationInfo([RaidCategory|#RaidCategory] raidCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| raidCategory | [RaidCategory|#RaidCategory] | The raid category to check participation for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isParticipating | bool | True if the player participated in the raid this week. |
| isCredited | bool | True if the player received credit for the raid this week. |

## Example

```lua
local participating, credited = GetPlayerRaidOfTheWeekParticipationInfo(ROTW_CATEGORY_DUNGEON)
