+++
title = "GetGamepadIconPathForKeyCode"
api_version = "101051"
category = "General"
+++

# GetGamepadIconPathForKeyCode

Returns the path, width, and height of the gamepad icon for a specific key code and disabled state.

## Signature

```lua
GetGamepadIconPathForKeyCode(*[KeyCode|#KeyCode]* _key_, *bool* _disabled_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| key | [KeyCode|#KeyCode] | The key code to look up. |
| disabled | bool | Whether the icon represents a disabled state. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| gamepadIcon | string:nilable | The path to the gamepad icon image. |
| width | integer:nilable | The width of the icon image. |
| height | integer:nilable | The height of the icon image. |

## Example

```lua
local icon, width, height = GetGamepadIconPathForKeyCode(keyCode, false)
