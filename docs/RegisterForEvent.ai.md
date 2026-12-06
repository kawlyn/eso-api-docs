+++
title = "RegisterForEvent"
api_version = "101051"
category = "General"
+++

# RegisterForEvent

Registers a callback function to be called when a specified event occurs.

## Signature

```lua
RegisterForEvent(string name, integer event, function callback, bool doOnce)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the event manager or control to register the event for. |
| event | integer | The event ID to listen for. |
| callback | function | The function to call when the event fires. |
| doOnce | bool | Whether to register the callback only once. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ret | bool | True if the event was successfully registered, otherwise false. |

## Example

```lua
control:RegisterForEvent(EVENT_DAILY_LOGIN_REWARDS_UPDATED, function() self:RefreshLayout() end)
