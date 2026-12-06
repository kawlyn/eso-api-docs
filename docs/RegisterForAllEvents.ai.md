+++
title = "RegisterForAllEvents"
api_version = "101051"
category = "General"
+++

# RegisterForAllEvents

Registers a callback function to be called for all events matching the specified name.

## Signature

```lua
RegisterForAllEvents(string name, function callback)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the event to register for. |
| callback | function | The function to call when the event occurs. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ret | bool | None |

## Example

```lua
eventManager:RegisterForAllEvents("MyEvent", function(...) print("Event fired") end)
