+++
title = "IsVirtualKeyboardOnScreen"
api_version = "101051"
category = "General"
+++

# IsVirtualKeyboardOnScreen

Checks whether the virtual keyboard is currently displayed on the screen.

## Signature

```lua
IsVirtualKeyboardOnScreen()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isVirtualKeyboardOnScreen | bool | True if the virtual keyboard is displayed, false otherwise. |

## Example

```lua
if not IsVirtualKeyboardOnScreen() then
    print("The virtual keyboard is not visible.")
end
