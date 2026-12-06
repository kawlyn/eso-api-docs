+++
title = "SetFocusByName"
api_version = "101051"
category = "General"
+++

# SetFocusByName

Sets the input focus to the control with the specified name, or clears the focus if the name is an empty string.

## Signature

```lua
SetFocusByName(*string* _name_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the control to focus, or an empty string to clear focus. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
WINDOW_MANAGER:SetFocusByName("")
