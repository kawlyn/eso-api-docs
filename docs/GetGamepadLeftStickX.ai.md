+++
title = "GetGamepadLeftStickX"
api_version = "101051"
category = "General"
+++

# GetGamepadLeftStickX

Returns the X-axis value of the left gamepad stick, optionally including the deadzone.

## Signature

```lua
GetGamepadLeftStickX(bool includeDeadzone)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| includeDeadzone | bool | Determines whether the deadzone is included in the calculation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| x | number | The X-axis value of the left gamepad stick. |

## Example

```lua
local x = GetGamepadLeftStickX(GAMEPAD_INCLUDE_DEADZONE)
