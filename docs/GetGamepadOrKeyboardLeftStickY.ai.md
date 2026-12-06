+++
title = "GetGamepadOrKeyboardLeftStickY"
api_version = "101051"
category = "General"
+++

# GetGamepadOrKeyboardLeftStickY

Returns the Y-axis value of the left stick input for either gamepad or keyboard controls.

## Signature

```lua
GetGamepadOrKeyboardLeftStickY(bool includeDeadzone)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| includeDeadzone | bool | Determines if the deadzone is included in the calculation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| GamepadOrKeyboardY | number | The Y-axis value of the left stick input. |

## Example

```lua
local yValue = GetGamepadOrKeyboardLeftStickY(GAMEPAD_INCLUDE_DEADZONE)
