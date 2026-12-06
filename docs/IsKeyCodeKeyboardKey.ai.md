+++
title = "IsKeyCodeKeyboardKey"
api_version = "101051"
category = "General"
+++

# IsKeyCodeKeyboardKey

Checks if the provided key code corresponds to a keyboard key.

## Signature

```lua
IsKeyCodeKeyboardKey(key)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| key | KeyCode | The key code to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isKeyboardKey | bool | True if the key code is a keyboard key, otherwise false. |

## Example

```lua
if IsKeyCodeKeyboardKey(KEY_1) then
    print("Key 1 is a keyboard key.")
end
