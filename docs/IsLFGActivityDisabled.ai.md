+++
title = "IsLFGActivityDisabled"
api_version = "101051"
category = "General"
+++

# IsLFGActivityDisabled

Checks if a specific LFG activity is disabled.

## Signature

```lua
IsLFGActivityDisabled(*integer* _activityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer | The ID of the LFG activity to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| disabled | bool | True if the activity is disabled, false otherwise. |

## Example

```lua
local isDisabled = IsLFGActivityDisabled(1)
