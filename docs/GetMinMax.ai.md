+++
title = "GetMinMax"
api_version = "101051"
category = "General"
+++

# GetMinMax

Retrieves the minimum and maximum values of a slider or scrollbar control.

## Signature

```lua
GetMinMax()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| min | number | The minimum value of the control. |
| max | number | The maximum value of the control. |

## Example

```lua
local min, max = self.slider:GetMinMax()
