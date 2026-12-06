+++
title = "SetGamepadVibration"
api_version = "101051"
category = "General"
+++

# SetGamepadVibration

Triggers vibration on the gamepad for a specified duration using intensity values for multiple motors and triggers.

## Signature

```lua
SetGamepadVibration(*integer* _durationMs_, *number* _firstMotor_, *number* _secondMotor_, *number* _thirdMotor_, *number* _fourthMotor_, *string* _debugSourceInfo_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| durationMs | integer | The duration of the vibration in milliseconds. |
| firstMotor | number | The intensity value for the first motor. |
| secondMotor | number | The intensity value for the second motor. |
| thirdMotor | number | The intensity value for the third motor. |
| fourthMotor | number | The intensity value for the fourth motor. |
| debugSourceInfo | string | A string used to identify the source of the vibration for debugging. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local duration = 500
local motor1 = 0.5
local motor2 = 0.0
local motor3 = 0.0
local motor4 = 0.0
local source = "custom feedback"
SetGamepadVibration(duration, motor1, motor2, motor3, motor4, source)
