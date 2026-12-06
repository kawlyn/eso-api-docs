+++
title = "IsHidden"
api_version = "101051"
category = "General"
+++

# IsHidden

Checks whether a control is currently hidden.

## Signature

```lua
IsHidden()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hidden | bool | True if the control is hidden, false otherwise. |

## Example

```lua
if control:IsHidden() then
    -- Logic for when the control is hidden
else
    -- Logic for when the control is visible
end
