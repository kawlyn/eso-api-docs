+++
title = "QueryEndlessDungeonLeaderboardData"
api_version = "101051"
category = "General"
+++

# QueryEndlessDungeonLeaderboardData

Queries the leaderboard data for a specific endless dungeon and returns the ready state of the data.

## Signature

```lua
QueryEndlessDungeonLeaderboardData(*[EndlessDungeonGroupType|#EndlessDungeonGroupType]* _endlessDungeonGroupType_, *integer* _endlessDungeonId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| endlessDungeonGroupType | [EndlessDungeonGroupType|#EndlessDungeonGroupType] | The group type of the endless dungeon. |
| endlessDungeonId | integer | The ID of the endless dungeon. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| readyState | [LeaderboardDataReadyState|#LeaderboardDataReadyState] | The ready state of the queried leaderboard data. |

## Example

```lua
local readyState = QueryEndlessDungeonLeaderboardData(queryData.endlessDungeonGroupType, queryData.endlessDungeonId)
if readyState == LEADERBOARD_DATA_READY then
    self:OnEndlessDungeonLeaderboardDataReceived(queryData.endlessDungeonGroupType, queryData.endlessDungeonId)
end
