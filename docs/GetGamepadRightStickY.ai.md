+++
title = "GetGamepadRightStickY"
api_version = "101051"
category = "General"
+++

# GetGamepadRightStickY

Returns the Y-axis value of the gamepad right stick, optionally including the deadzone.

## Signature

```lua
GetGamepadRightStickY(bool includeDeadzone)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| includeDeadzone | bool | Whether to include the deadzone in the returned value. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| y | number | The Y-axis value of the gamepad right stick. |

## Example

```lua
local y = GetGamepadRightStickY(GAMEPAD_INCLUDE_DEADZONE)
