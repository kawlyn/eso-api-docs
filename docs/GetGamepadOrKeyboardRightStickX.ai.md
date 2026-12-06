+++
title = "GetGamepadOrKeyboardRightStickX"
api_version = "101051"
category = "General"
+++

# GetGamepadOrKeyboardRightStickX

Returns the X-axis value of the right stick input for gamepad or keyboard.

## Signature

```lua
GetGamepadOrKeyboardRightStickX(bool includeDeadzone)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| includeDeadzone | bool | Determines if the deadzone is included in the calculation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| GamepadOrKeyboardX | number | The X-axis value of the right stick input. |

## Example

```lua
local rightStickX = GetGamepadOrKeyboardRightStickX(GAMEPAD_INCLUDE_DEADZONE)
