+++
title = "GetThumbNormalizedPosition"
api_version = "101051"
category = "General"
+++

# GetThumbNormalizedPosition

Returns the normalized X and Y coordinates of the thumb on a slider control.

## Signature

```lua
GetThumbNormalizedPosition()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedX | number | The normalized X coordinate of the thumb. |
| normalizedY | number | The normalized Y coordinate of the thumb. |

## Example

```lua
local normalizedX, normalizedY = self.colorSelect:GetThumbNormalizedPosition()
