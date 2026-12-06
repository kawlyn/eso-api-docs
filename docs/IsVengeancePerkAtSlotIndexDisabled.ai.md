+++
title = "IsVengeancePerkAtSlotIndexDisabled"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsVengeancePerkAtSlotIndexDisabled

Checks whether a vengeance perk is disabled for a specific slot index and role index.

## Signature

```lua
IsVengeancePerkAtSlotIndexDisabled(*[VengeancePerkSlotFlags|#VengeancePerkSlotFlags]* _slotFlag_, *luaindex* _slotIndex_, *luaindex:nilable* _roleIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| slotFlag | [VengeancePerkSlotFlags|#VengeancePerkSlotFlags] | The slot flag to check. |
| slotIndex | luaindex | The slot index to check. |
| roleIndex | luaindex:nilable | The role index to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isDisabled | bool | True if the perk is disabled, false otherwise. |

## Example

No examples found in call sites.
