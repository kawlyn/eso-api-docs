+++
title = "GetRewardTrackBackgroundFileIndex"
api_version = "101051"
category = "General"
+++

# GetRewardTrackBackgroundFileIndex

Returns the file index for the background texture of a specific reward track.

## Signature

```lua
GetRewardTrackBackgroundFileIndex(*integer* _rewardTrackId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackId | integer | The ID of the reward track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| fileIndex | textureName | The file index for the reward track background. |

## Example

```lua
local fileIndex = GetRewardTrackBackgroundFileIndex(rewardTrackId)
