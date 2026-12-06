+++
title = "GetWorldEventCurrentStepExpireTimeS"
api_version = "101051"
category = "General"
+++

# GetWorldEventCurrentStepExpireTimeS

Returns the expiration time of the current step of a world event in seconds.

## Signature

```lua
GetWorldEventCurrentStepExpireTimeS(*integer* _worldEventInstanceId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| worldEventInstanceId | integer | The unique identifier of the world event instance. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| endTimeS | integer53 | The expiration time of the current step in seconds. Returns 0 if the step has expired. |

## Example

```lua
local expireTime = GetWorldEventCurrentStepExpireTimeS(worldEventInstanceId)
if expireTime > 0 then
    print("Event step is still active.")
end
