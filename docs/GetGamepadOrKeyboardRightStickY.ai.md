+++
title = "GetGamepadOrKeyboardRightStickY"
api_version = "101051"
category = "General"
+++

# GetGamepadOrKeyboardRightStickY

Returns the Y-axis value of the right stick input for either gamepad or keyboard controls, optionally including the deadzone.

## Signature

```lua
GetGamepadOrKeyboardRightStickY(bool includeDeadzone)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| includeDeadzone | bool | Determines whether to include the deadzone in the calculation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| GamepadOrKeyboardY | number | The Y-axis value of the right stick input. |

## Example

```lua
local rightStickY = GetGamepadOrKeyboardRightStickY(true)
