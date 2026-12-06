+++
title = "UnregisterForEvent"
api_version = "101051"
category = "General"
+++

# UnregisterForEvent

Stops listening for a specific event for a named event manager.

## Signature

```lua
UnregisterForEvent(string name, integer event)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the event manager. |
| event | integer | The event ID to stop listening for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ret | bool | True if the event was successfully unregistered, false otherwise. |

## Example

```lua
EVENT_MANAGER:UnregisterForEvent("MyManager", EVENT_ADD_ON_LOADED)
