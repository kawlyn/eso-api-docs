+++
title = "SetTranslateOffsets"
api_version = "101051"
category = "General"
+++

# SetTranslateOffsets

Sets the start and end translation offsets of an animation.

## Signature

```lua
SetTranslateOffsets(*layout_measurement* _startX_, *layout_measurement* _startY_, *layout_measurement* _endX_, *layout_measurement* _endY_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| startX | layout_measurement | The start X offset. |
| startY | layout_measurement | The start Y offset. |
| endX | layout_measurement | The end X offset. |
| endY | layout_measurement | The end Y offset. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
translateAnimation:SetTranslateOffsets(startX, startY, startZ, endX, endY, endZ)
```
