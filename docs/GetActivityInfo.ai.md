+++
title = "GetActivityInfo"
api_version = "101051"
category = "General"
+++

# GetActivityInfo

Retrieves metadata for an activity, including its name, level and champion point requirements, group size, description, and sort order.

## Signature

```lua
GetActivityInfo(*integer* _activityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer | The ID of the activity to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the activity. |
| levelMin | integer | The minimum level requirement. |
| levelMax | integer | The maximum level requirement. |
| championPointsMin | integer | The minimum champion point requirement. |
| championPointsMax | integer | The maximum champion point requirement. |
| groupType | LFGGroupType | The type of group required. |
| minGroupSize | integer | The minimum number of players required. |
| description | string | The description of the activity. |
| sortOrder | integer | The sort order of the activity. |

## Example

```lua
local activityId = GetActivityIdByTypeAndIndex(activityType, index)
local rawName, levelMin, levelMax, championPointsMin, championPointsMax, groupType, minGroupSize, description, sortOrder = GetActivityInfo(activityId)
