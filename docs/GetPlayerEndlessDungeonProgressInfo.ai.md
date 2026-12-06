+++
title = "GetPlayerEndlessDungeonProgressInfo"
api_version = "101051"
category = "General"
+++

# GetPlayerEndlessDungeonProgressInfo

Returns whether the player is currently in progress or has completed a specific endless dungeon.

## Signature

```lua
GetPlayerEndlessDungeonProgressInfo(*[EndlessDungeonGroupType|#EndlessDungeonGroupType]* _endlessDungeonGroupType_, *integer* _endlessDungeonId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| endlessDungeonGroupType | EndlessDungeonGroupType | The type of endless dungeon group. |
| endlessDungeonId | integer | The ID of the endless dungeon. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| inProgress | bool | True if the player is currently in the endless dungeon. |
| complete | bool | True if the player has completed the endless dungeon. |

## Example

```lua
local inProgress, complete = GetPlayerEndlessDungeonProgressInfo(EndlessDungeonGroupType.Dungeon, 1)
