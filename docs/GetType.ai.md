+++
title = "GetType"
api_version = "101051"
category = "General"
+++

# GetType

Returns the type of the control as a ControlType enum value.

## Signature

```lua
GetType()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| type | ControlType | Returns the type of the control as a ControlType enum value. |

## Example

```lua
local controlType = control:GetType()
if controlType == CT_TEXTURE then
    -- Handle texture control
end
