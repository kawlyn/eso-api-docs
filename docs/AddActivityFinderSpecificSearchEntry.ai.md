+++
title = "AddActivityFinderSpecificSearchEntry"
api_version = "101051"
category = "General"
+++

# AddActivityFinderSpecificSearchEntry

Adds a specific activity to the activity finder search entry list.

## Signature

```lua
AddActivityFinderSpecificSearchEntry(*integer* _activityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer | The ID of the activity to add. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local activityId = 12345
AddActivityFinderSpecificSearchEntry(activityId)
