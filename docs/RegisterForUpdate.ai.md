+++
title = "RegisterForUpdate"
api_version = "101051"
category = "General"
+++

# RegisterForUpdate

Registers a function to be called repeatedly at a specified interval.

## Signature

```lua
RegisterForUpdate(string name, integer minInterval, function callback, bool doOnce)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name used to identify the update registration. |
| minInterval | integer | The minimum time in milliseconds between calls. |
| callback | function | The function to call. |
| doOnce | bool | Whether to call the callback only once. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ret | bool | Whether the registration was successful. |

## Example

```lua
EVENT_MANAGER:RegisterForUpdate("MyUpdateName", 100, function() print("Update") end)
