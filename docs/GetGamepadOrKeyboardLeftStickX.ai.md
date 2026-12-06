+++
title = "GetGamepadOrKeyboardLeftStickX"
api_version = "101051"
category = "General"
+++

# GetGamepadOrKeyboardLeftStickX

Returns the X-axis input value from either the gamepad left stick or the keyboard left arrow keys.

## Signature

```lua
GetGamepadOrKeyboardLeftStickX(bool includeDeadzone)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| includeDeadzone | bool | Determines if the deadzone is included in the calculation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| GamepadOrKeyboardX | number | The X-axis value of the input. |

## Example

```lua
local xValue = GetGamepadOrKeyboardLeftStickX(GAMEPAD_INCLUDE_DEADZONE)
