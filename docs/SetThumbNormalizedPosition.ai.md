+++
title = "SetThumbNormalizedPosition"
api_version = "101051"
category = "General"
+++

# SetThumbNormalizedPosition

Sets the normalized X and Y coordinates for the thumb of a control.

## Signature

```lua
SetThumbNormalizedPosition(number normalizedX, number normalizedY)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedX | number | The normalized X coordinate for the thumb. |
| normalizedY | number | The normalized Y coordinate for the thumb. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
self.colorSelect:SetThumbNormalizedPosition(self.colorSelectNormalizedX, self.colorSelectNormalizedY)
