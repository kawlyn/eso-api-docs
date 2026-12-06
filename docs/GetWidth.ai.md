+++
title = "GetWidth"
api_version = "101051"
category = "General"
+++

# GetWidth

Returns the width of a control in pixels.

## Signature

```lua
GetWidth()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| width | number | The width of the control in pixels. |

## Example

```lua
local control = GetControl(1, "MyControl")
local width = control:GetWidth()
print(width)
