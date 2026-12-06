+++
title = "IsHandlerSet"
api_version = "101051"
category = "General"
+++

# IsHandlerSet

Checks if a specific handler function is set for a control.

## Signature

```lua
IsHandlerSet(*string* _handlerName_, *string* _name_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| handlerName | string | The name of the handler to check. |
| name | string | The name of the control. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSet | bool | True if the handler is set, false otherwise. |

## Example

```lua
if not timeRemainingLabel:IsHandlerSet("OnUpdate") then
    timeRemainingLabel:SetHandler("OnUpdate", function(_, frameTimeS)
        if frameTimeS > timeRemainingLabel.nextUpdateS then
            ZO_TimedActivities_Shared.RefreshTimeRemaining(timedActivityData, timeRemainingLabel)
        end
    end)
end
