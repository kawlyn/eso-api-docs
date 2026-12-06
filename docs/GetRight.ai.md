+++
title = "GetRight"
api_version = "101051"
category = "General"
+++

# GetRight

Returns the right edge coordinate of the control.

## Signature

```lua
GetRight()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| right | number | The right edge coordinate of the control. |

## Example

```lua
local rightEdge = control:GetRight()
if rightEdge > parent:GetRight() then
    -- Handle overflow
end
