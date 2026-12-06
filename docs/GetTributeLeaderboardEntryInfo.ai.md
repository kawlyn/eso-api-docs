+++
title = "GetTributeLeaderboardEntryInfo"
api_version = "101051"
category = "General"
+++

# GetTributeLeaderboardEntryInfo

Retrieves information for a specific entry in the Tribute Leaderboard.

## Signature

```lua
GetTributeLeaderboardEntryInfo(*[TributeLeaderboardType|#TributeLeaderboardType]* _tributeLeaderboardType_, *luaindex* _entryIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tributeLeaderboardType | [TributeLeaderboardType|#TributeLeaderboardType] | None |
| entryIndex | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rank | integer | None |
| displayName | string | None |
| characterName | string | None |
| score | integer | None |

## Example

```lua
local function GetSingleTributeEntryInfo(entryIndex, tributeLeaderboardType)
    return GetTributeLeaderboardEntryInfo(tributeLeaderboardType, entryIndex)
end
