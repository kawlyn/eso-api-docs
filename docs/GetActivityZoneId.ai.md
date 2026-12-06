+++
title = "GetActivityZoneId"
api_version = "101051"
category = "General"
+++

# GetActivityZoneId

Returns the zone ID associated with the specified activity ID.

## Signature

```lua
GetActivityZoneId(*integer* _activityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer | The ID of the activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the activity's zone. |

## Example

```lua
self.zoneId = GetActivityZoneId(activityId)
