+++
title = "GetMouseIconPathForKeyCode"
api_version = "101051"
category = "General"
+++

# GetMouseIconPathForKeyCode

Returns the path, width, and height of the mouse icon associated with the specified key code.

## Signature

```lua
GetMouseIconPathForKeyCode(*[KeyCode|#KeyCode]* _key_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| key | [KeyCode|#KeyCode] | The key code to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mouseIcon | string:nilable | The path to the mouse icon texture, or nil if no icon exists. |
| width | integer:nilable | The width of the mouse icon. |
| height | integer:nilable | The height of the mouse icon. |

## Example

```lua
local mouseIcon, mouseWidth, mouseHeight = GetMouseIconPathForKeyCode(KEYBINDINGS_LEFT_CLICK)
if mouseIcon then
    print(mouseIcon, mouseWidth, mouseHeight)
end
