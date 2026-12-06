+++
title = "GetNumChildren"
api_version = "101051"
category = "General"
+++

# GetNumChildren

Returns the number of child controls attached to the control.

## Signature

```lua
GetNumChildren()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numChildren | integer | The number of child controls attached to the control. |

## Example

```lua
local numChildren = control:GetNumChildren()
