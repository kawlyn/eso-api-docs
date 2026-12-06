+++
title = "GetKeyboardIconPathForKeyCode"
api_version = "101051"
category = "General"
+++

# GetKeyboardIconPathForKeyCode

Returns the path, width, and height of the keyboard icon for a specific key code and disabled state.

## Signature

```lua
GetKeyboardIconPathForKeyCode(*[KeyCode|#KeyCode]* _key_, *bool* _disabled_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| key | [KeyCode|#KeyCode] |  |
| disabled | bool |  |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keyboardIcon | string:nilable |  |
| width | integer:nilable |  |
| height | integer:nilable |  |

## Example

```lua
local keyboardIcon, keyboardWidth, keyboardHeight = GetKeyboardIconPathForKeyCode(keyCode, disabled)
if keyboardIcon then
    return keyboardIcon, keyboardWidth, keyboardHeight
end
