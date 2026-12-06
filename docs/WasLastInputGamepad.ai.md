+++
title = "WasLastInputGamepad"
api_version = "101051"
category = "General"
+++

# WasLastInputGamepad

Returns true if the last input method used was a gamepad.

## Signature

```lua
WasLastInputGamepad()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| lastInputWasGamepad | bool | True if the last input method used was a gamepad. |

## Example

```lua
local gamepadInput = WasLastInputGamepad()
