+++
title = "GetVibrationInfoFromTrigger"
api_version = "101051"
category = "General"
+++

# GetVibrationInfoFromTrigger

Returns vibration information details for a specified trigger type.

## Signature

```lua
GetVibrationInfoFromTrigger([GamepadVibrationTrigger|#GamepadVibrationTrigger] triggerType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| triggerType | [GamepadVibrationTrigger|#GamepadVibrationTrigger] | The type of vibration trigger to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| durationMS | integer | The duration of the vibration in milliseconds. |
| coarseMotor | number | The intensity of the coarse motor. |
| fineMotor | number | The intensity of the fine motor. |
| leftTriggerMotor | number | The intensity of the left trigger motor. |
| rightTriggerMotor | number | The intensity of the right trigger motor. |
| foundInfo | bool | Indicates whether vibration information was found. |
| debugSourceInfo | string | Debug information about the vibration source. |

## Example

```lua
local info = GetVibrationInfoFromTrigger(GamepadVibrationTrigger.Hit)
