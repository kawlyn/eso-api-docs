+++
title = "RegisterForPostEffectsUpdate"
api_version = "101051"
category = "General"
+++

# RegisterForPostEffectsUpdate

Registers a callback function to be executed after effects updates, respecting a minimum interval and optional one-time execution flag.

## Signature

```lua
RegisterForPostEffectsUpdate(string name, integer minInterval, function callback, bool doOnce)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | A unique string identifier for the update registration. |
| minInterval | integer | The minimum time in seconds between successive callback executions. |
| callback | function | The function to call when the update occurs. |
| doOnce | bool | If true, the callback executes only once. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ret | bool | True if the registration was successful, otherwise false. |

## Example

No examples found in call sites.
