+++
title = "GetPlayerRaidParticipationInfo"
api_version = "101051"
category = "General"
+++

# GetPlayerRaidParticipationInfo

Returns two boolean values indicating whether the player participated in and received credit for a specific raid.

## Signature

```lua
GetPlayerRaidParticipationInfo(*integer* _raidId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| raidId | integer | The ID of the raid to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isParticipating | bool | True if the player participated in the raid. |
| isCredited | bool | True if the player received credit for the raid. |

## Example

```lua
local participating, credited = GetPlayerRaidParticipationInfo(12345)
