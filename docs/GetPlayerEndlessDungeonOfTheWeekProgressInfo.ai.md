+++
title = "GetPlayerEndlessDungeonOfTheWeekProgressInfo"
api_version = "101051"
category = "General"
+++

# GetPlayerEndlessDungeonOfTheWeekProgressInfo

Retrieves the progress status for the player's current Endless Dungeon of the Week.

## Signature

```lua
GetPlayerEndlessDungeonOfTheWeekProgressInfo([EndlessDungeonGroupType|#EndlessDungeonGroupType] endlessDungeonGroupType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| endlessDungeonGroupType | [EndlessDungeonGroupType|#EndlessDungeonGroupType] | The group type of the Endless Dungeon to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| inProgress | bool | True if the player is currently in the Endless Dungeon of the Week. |
| complete | bool | True if the Endless Dungeon of the Week challenge is complete. |

## Example

```lua
local inProgress, complete = GetPlayerEndlessDungeonOfTheWeekProgressInfo(EndlessDungeonGroupType.Dungeon)
