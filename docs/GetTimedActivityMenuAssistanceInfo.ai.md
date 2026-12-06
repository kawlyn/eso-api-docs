+++
title = "GetTimedActivityMenuAssistanceInfo"
api_version = "101051"
category = "General"
+++

# GetTimedActivityMenuAssistanceInfo

Returns information regarding menu assistance for a specific timed activity.

## Signature

```lua
GetTimedActivityMenuAssistanceInfo(*integer* _timedActivityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| timedActivityId | integer | The ID of the timed activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| menuAssistanceType | MenuAssistanceType | The type of menu assistance. |
| referenceData | integer | Reference data for the assistance. |

## Example

```lua
local menuAssistanceType, referenceData = GetTimedActivityMenuAssistanceInfo(activityId)
