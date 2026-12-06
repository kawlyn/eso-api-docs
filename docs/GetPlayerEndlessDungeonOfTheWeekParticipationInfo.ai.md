+++
title = "GetPlayerEndlessDungeonOfTheWeekParticipationInfo"
api_version = "101051"
category = "General"
+++

# GetPlayerEndlessDungeonOfTheWeekParticipationInfo

Returns whether the player participated and is credited for the weekly endless dungeon of the specified group type.

## Signature

```lua
GetPlayerEndlessDungeonOfTheWeekParticipationInfo(endlessDungeonGroupType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| endlessDungeonGroupType | EndlessDungeonGroupType | The group type of the endless dungeon. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isParticipating | bool | True if the player participated in the weekly endless dungeon. |
| isCredited | bool | True if the player is credited for the weekly endless dungeon. |

## Example

```lua
local participating, credited = GetPlayerEndlessDungeonOfTheWeekParticipationInfo(EndlessDungeonGroupType.Dungeon)
