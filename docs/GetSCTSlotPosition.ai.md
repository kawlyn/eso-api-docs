+++
title = "GetSCTSlotPosition"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetSCTSlotPosition

Returns the anchor type, anchor point, and offsets for a specific slot index.

## Signature

```lua
GetSCTSlotPosition(luaindex slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| slotIndex | luaindex | The index of the slot. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| SCTAnchorType | SCTUnitAnchorType | The anchor type for the slot. |
| anchorPoint | AnchorPosition | The anchor point relative to the anchor type. |
| UIOffsetX | number | The horizontal offset in UI units. |
| UIOffsetY | number | The vertical offset in UI units. |
| cameraOffsetRight | number | The camera offset to the right. |
| cameraOffsetUp | number | The camera offset upward. |

## Example

No examples found in call sites.
