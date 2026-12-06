+++
title = "GetRewardTrackDisplayName"
api_version = "101051"
category = "General"
+++

# GetRewardTrackDisplayName

Returns the display name string for a specific reward track ID.

## Signature

```lua
GetRewardTrackDisplayName(*integer* _rewardTrackId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackId | integer | The ID of the reward track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the reward track. |

## Example

```lua
local trackId = 1
local trackName = GetRewardTrackDisplayName(trackId)
