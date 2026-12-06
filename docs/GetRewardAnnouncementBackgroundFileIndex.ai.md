+++
title = "GetRewardAnnouncementBackgroundFileIndex"
api_version = "101051"
category = "General"
+++

# GetRewardAnnouncementBackgroundFileIndex

Returns the file index for the background texture of a reward announcement.

## Signature

```lua
GetRewardAnnouncementBackgroundFileIndex(*integer* _rewardId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| fileIndex | textureName | The file index for the announcement background. |

## Example

```lua
local backgroundIndex = GetRewardAnnouncementBackgroundFileIndex(rewardId)
