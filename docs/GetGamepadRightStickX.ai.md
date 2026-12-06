+++
title = "GetGamepadRightStickX"
api_version = "101051"
category = "General"
+++

# GetGamepadRightStickX

Retrieves the X-axis value of the right stick on a gamepad controller.

## Signature

```lua
GetGamepadRightStickX(bool includeDeadzone)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| includeDeadzone | bool | Determines if the deadzone is included in the calculation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| x | number | The X-axis value of the right stick. |

## Example

```lua
local x = GetGamepadRightStickX(GAMEPAD_INCLUDE_DEADZONE)
