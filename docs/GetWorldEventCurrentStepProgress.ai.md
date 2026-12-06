+++
title = "GetWorldEventCurrentStepProgress"
api_version = "101051"
category = "General"
+++

# GetWorldEventCurrentStepProgress

Returns the current and maximum progress values for a specific world event instance.

## Signature

```lua
GetWorldEventCurrentStepProgress(integer worldEventInstanceId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| worldEventInstanceId | integer | The ID of the world event instance. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentProgress | integer | The current progress value. |
| maxProgress | integer | The maximum progress value. |

## Example

```lua
local currentProgress, maxProgress = GetWorldEventCurrentStepProgress(worldEventInstanceId)
