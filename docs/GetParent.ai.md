+++
title = "GetParent"
api_version = "101051"
category = "General"
+++

# GetParent

Returns the parent control of the control on which this function is called.

## Signature

```lua
GetParent()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| parentControl | object | Returns the parent control of the control on which this function is called. |

## Example

```lua
local parentControl = self.control:GetParent()
