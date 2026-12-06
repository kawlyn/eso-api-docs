+++
title = "LoseFocus"
api_version = "101051"
category = "General"
+++

# LoseFocus

Removes focus from a control.

## Signature

```lua
LoseFocus()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local editBox = GetControl("MyControl", "EditBox")
if editBox:HasFocus() then
    editBox:LoseFocus()
end
