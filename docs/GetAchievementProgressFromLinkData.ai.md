+++
title = "GetAchievementProgressFromLinkData"
api_version = "101051"
category = "General"
+++

# GetAchievementProgressFromLinkData

Parses achievement progress data to determine the number of completed criteria.

## Signature

```lua
GetAchievementProgressFromLinkData(achievementId, progress)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The achievement ID. |
| progress | string | The progress data string. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numCompleted | integer | The number of completed criteria. |

## Example

```lua
local numCompleted = GetAchievementProgressFromLinkData(achievementId, progress)
