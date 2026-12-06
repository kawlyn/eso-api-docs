+++
title = "GetActivityName"
api_version = "101051"
category = "General"
+++

# GetActivityName

Returns the localized name of an activity based on the provided activity ID.

## Signature

```lua
GetActivityName(*integer* _activityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer | The ID of the activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The localized name of the activity. |

## Example

```lua
local activityId = 1
local activityName = GetActivityName(activityId)
print(activityName)
