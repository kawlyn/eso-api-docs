+++
title = "HasFocus"
api_version = "101051"
category = "General"
+++

# HasFocus

Checks if the control currently has focus.

## Signature

```lua
HasFocus()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| focused | bool | Returns true if the control has focus, otherwise false. |

## Example

```lua
if self.searchBox:HasFocus() then
    self.searchBox:LoseFocus()
end
