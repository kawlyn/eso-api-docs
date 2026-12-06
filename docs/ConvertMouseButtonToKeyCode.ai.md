+++
title = "ConvertMouseButtonToKeyCode"
api_version = "101051"
category = "General"
+++

# ConvertMouseButtonToKeyCode

Converts a mouse button index into a key code.

## Signature

```lua
ConvertMouseButtonToKeyCode([MouseButtonIndex|#MouseButtonIndex] mouseButton)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mouseButton | MouseButtonIndex|#MouseButtonIndex | The mouse button index to convert. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| key | KeyCode|#KeyCode | The corresponding key code. |

## Example

```lua
local mouseButtonAsKeyCode = ConvertMouseButtonToKeyCode(button)
