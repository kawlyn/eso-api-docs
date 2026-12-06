+++
title = "GetGamepadLeftStickY"
api_version = "101051"
category = "General"
+++

# GetGamepadLeftStickY

Returns the Y-axis value of the left gamepad stick, optionally including the deadzone.

## Signature

```lua
GetGamepadLeftStickY(bool includeDeadzone)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| includeDeadzone | bool | Determines if the deadzone is included in the returned value. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| y | number | The Y-axis value of the left gamepad stick. |

## Example

```lua
local yValue = GetGamepadLeftStickY(GAMEPAD_INCLUDE_DEADZONE)
