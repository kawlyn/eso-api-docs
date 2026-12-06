+++
title = "IsActivityAvailableFromPlayerLocation"
api_version = "101051"
category = "General"
+++

# IsActivityAvailableFromPlayerLocation

Checks whether a specific activity is available at the player's current location.

## Signature

```lua
IsActivityAvailableFromPlayerLocation(*integer* _activityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer | The ID of the activity to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isActivityAvailableFromPlayerLocation | bool | True if the activity is available, false otherwise. |

## Example

```lua
local activityId = 123
if IsActivityAvailableFromPlayerLocation(activityId) then
    print("Activity is available")
end
