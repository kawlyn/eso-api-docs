+++
title = "AddPoint"
api_version = "101051"
category = "General"
+++

# AddPoint

Adds a point to a control or polygon object using normalized coordinates.

## Signature

```lua
AddPoint(number normalizedX, number normalizedY)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedX | number | The normalized X coordinate. |
| normalizedY | number | The normalized Y coordinate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local myControl = ZO_Control:New(...)
myControl:AddPoint(0.5, 0.5)
