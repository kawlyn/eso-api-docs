+++
title = "GetNumActivitySetActivities"
api_version = "101051"
category = "General"
+++

# GetNumActivitySetActivities

Returns the total number of activities in a specific activity set.

## Signature

```lua
GetNumActivitySetActivities(activitySetId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activitySetId | integer | The ID of the activity set to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer | The total number of activities in the activity set. |

## Example

```lua
local activitySetId = 12345
local numActivities = GetNumActivitySetActivities(activitySetId)

for i = 1, numActivities do
    local activityId = GetActivitySetActivityIdByIndex(activitySetId, i)
    print("Activity ID: " .. activityId)
end
