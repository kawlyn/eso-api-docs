+++
title = "SetThickness"
api_version = "101051"
category = "General"
+++

# SetThickness

Sets the thickness of a control.

## Signature

```lua
SetThickness(*layout_measurement* _thickness_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| thickness | layout_measurement | The thickness value to set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local thickness = 10
lineControl:SetThickness(thickness)
