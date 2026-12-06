+++
title = "GetSpace"
api_version = "101051"
category = "General"
+++

# GetSpace

Retrieves the space of a control.

## Signature

```lua
GetSpace()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| space | Space | The space of the control. |

## Example

```lua
local space = control:GetSpace()
if space ~= SPACE_INTERFACE then
    -- Logic for non-interface space
end
