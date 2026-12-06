+++
title = "GetPlayerRaidProgressInfo"
api_version = "101051"
category = "General"
+++

# GetPlayerRaidProgressInfo

Returns whether a specific raid is currently in progress or completed based on the provided raid ID.

## Signature

```lua
GetPlayerRaidProgressInfo(*integer* _raidId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| raidId | integer | The ID of the raid to check progress for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| inProgress | bool | True if the raid is currently in progress. |
| complete | bool | True if the raid is completed. |

## Example

```lua
local raidInProgress, raidComplete = GetPlayerRaidProgressInfo(raidId)
