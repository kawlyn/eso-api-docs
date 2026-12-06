+++
title = "IsControlHidden"
api_version = "101051"
category = "General"
+++

# IsControlHidden

Checks whether a control is currently hidden and returns true if it is.

## Signature

```lua
IsControlHidden()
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
if not control:IsControlHidden() then
    -- Logic to execute when the control is visible
end
