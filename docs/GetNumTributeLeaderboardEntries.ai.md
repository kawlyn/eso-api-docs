+++
title = "GetNumTributeLeaderboardEntries"
api_version = "101051"
category = "General"
+++

# GetNumTributeLeaderboardEntries

Returns the number of entries for the specified tribute leaderboard type.

## Signature

```lua
GetNumTributeLeaderboardEntries(*[TributeLeaderboardType|#TributeLeaderboardType]* _tributeLeaderboardType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tributeLeaderboardType | [TributeLeaderboardType|#TributeLeaderboardType] | The tribute leaderboard type to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numLeaderboardEntries | integer | The number of entries for the specified leaderboard type. |

## Example

```lua
local tributeType = TRIBUTE_LEADERBOARD_TYPE_WEEKLY
local count = GetNumTributeLeaderboardEntries(tributeType)
