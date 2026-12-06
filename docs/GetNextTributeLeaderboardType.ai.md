+++
title = "GetNextTributeLeaderboardType"
api_version = "101051"
category = "General"
+++

# GetNextTributeLeaderboardType

Returns the next leaderboard type in the sequence starting from the specified type.

## Signature

```lua
GetNextTributeLeaderboardType(*[TributeLeaderboardType|#TributeLeaderboardType]:nilable* _lastTributeLeaderboardType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastTributeLeaderboardType | [TributeLeaderboardType|#TributeLeaderboardType]:nilable | The previous leaderboard type to find the successor of. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextTributeLeaderboardType | [TributeLeaderboardType|#TributeLeaderboardType]:nilable | The next leaderboard type in the sequence, or nil if the last type was reached. |

## Example

```lua
local nextType = GetNextTributeLeaderboardType(currentType)
