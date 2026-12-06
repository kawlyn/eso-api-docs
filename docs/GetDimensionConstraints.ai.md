+++
title = "GetDimensionConstraints"
api_version = "101051"
category = "General"
+++

# GetDimensionConstraints

Retrieves the minimum and maximum width and height constraints of a control.

## Signature

```lua
GetDimensionConstraints()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| minWidth | number | The minimum width constraint. |
| minHeight | number | The minimum height constraint. |
| maxWidth | number | The maximum width constraint. |
| maxHeight | number | The maximum height constraint. |

## Example

```lua
local minWidth, minHeight, maxWidth, maxHeight = control:GetDimensionConstraints()
