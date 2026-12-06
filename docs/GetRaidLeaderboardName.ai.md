+++
title = "GetRaidLeaderboardName"
api_version = "101051"
category = "General"
+++

# GetRaidLeaderboardName

Returns the name of a raid based on the provided raid identifier.

## Signature

```lua
GetRaidLeaderboardName(*integer* _raidId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| raidId | integer | The unique identifier of the raid. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the raid. |

## Example

```lua
local raidName = GetRaidLeaderboardName(raidId)
