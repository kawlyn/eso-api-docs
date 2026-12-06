+++
title = "GetWorldEventStepTimerTextOverride"
api_version = "101051"
category = "General"
+++

# GetWorldEventStepTimerTextOverride

Retrieves a custom text override for the timer label of a world event step.

## Signature

```lua
GetWorldEventStepTimerTextOverride(*integer* _stepDefId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| stepDefId | integer | Identifies the world event step definition. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timerTextOverride | string | The custom text override for the timer label, or an empty string if no override is set. |

## Example

```lua
local timerText = GetWorldEventStepTimerTextOverride()
if timerText == "" then
    timerText = GetString(SI_DYNAMIC_EVENTS_TIMER_LABEL)
end
