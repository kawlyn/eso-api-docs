+++
title = "AddFilterForEvent"
api_version = "101051"
category = "General"
+++

# AddFilterForEvent

Adds a filter to an event for a specific name and returns a boolean indicating success.

## Signature

```lua
AddFilterForEvent(string name, integer event, variant filterParameter)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the event filter. |
| event | integer | The event ID to filter. |
| filterParameter | variant | The filter parameter. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| success | bool | Indicates if the filter was added successfully. |

## Example

```lua
control:AddFilterForEvent(EVENT_LEVEL_UPDATE, REGISTER_FILTER_UNIT_TAG, "companion")
