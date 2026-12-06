+++
title = "DoesGameHaveFocus"
api_version = "101051"
category = "General"
+++

# DoesGameHaveFocus

Checks whether the game window currently has input focus.

## Signature

```lua
DoesGameHaveFocus()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasFocus | bool | `True` if the game window has focus, `False` otherwise. |

## Example

```lua
if not DoesGameHaveFocus() then
    return
end
