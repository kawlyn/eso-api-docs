+++
title = "IsKeyboardUISupported"
api_version = "101051"
category = "General"
+++

# IsKeyboardUISupported

Checks if the keyboard UI is supported on the current platform.

## Signature

```lua
IsKeyboardUISupported()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
|  |  | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isKeyboardUISupported | bool | Returns true if the keyboard UI is supported. |

## Example

```lua
if IsKeyboardUISupported() then
    print("Keyboard UI is supported")
end
