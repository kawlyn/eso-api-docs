+++
title = "GetKeyboardLayout"
api_version = "101051"
category = "General"
+++

# GetKeyboardLayout

Retrieves the current keyboard layout identifier or name.

## Signature

```lua
GetKeyboardLayout()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keyboardLayout | string | The current keyboard layout identifier or name. |

## Example

```lua
UpdateCurrentKeyboardLayout(GetKeyboardLayout())
