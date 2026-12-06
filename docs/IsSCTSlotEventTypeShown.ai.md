+++
title = "IsSCTSlotEventTypeShown"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsSCTSlotEventTypeShown

Checks whether a specific slot event type is currently shown for the given slot index.

## Signature

```lua
IsSCTSlotEventTypeShown(*luaindex* _slotIndex_, *[SCTEventType|#SCTEventType]* _eventType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| slotIndex | luaindex | The index of the slot to check. |
| eventType | [SCTEventType|#SCTEventType] | The event type to check for visibility. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isShown | bool | True if the event type is shown for the slot, false otherwise. |

## Example

No examples found in call sites.
