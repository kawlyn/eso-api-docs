+++
title = "GetMostRecentGamepadType"
api_version = "101051"
category = "General"
+++

# GetMostRecentGamepadType

Returns the type of gamepad used most recently.

## Signature

```lua
GetMostRecentGamepadType()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| | | |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mostRecentGamepadType | GamepadType | Returns the type of gamepad used most recently. |

## Example

```lua
local mostRecentGamepadType = GetMostRecentGamepadType()
if GAMEPAD_TYPE_HAS_SOUTHERN_LEFT_STICK[mostRecentGamepadType] then
    -- swap dpad and left stick
end
