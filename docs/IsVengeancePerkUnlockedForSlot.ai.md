+++
title = "IsVengeancePerkUnlockedForSlot"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsVengeancePerkUnlockedForSlot

Checks if a vengeance perk is unlocked for a specific slot and role index.

## Signature

```lua
IsVengeancePerkUnlockedForSlot(*integer* _perkDefId_, *[VengeancePerkSlotFlags|#VengeancePerkSlotFlags]* _slotFlag_, *luaindex:nilable* _roleIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| perkDefId | integer | The definition ID of the vengeance perk to check. |
| slotFlag | [VengeancePerkSlotFlags|#VengeancePerkSlotFlags] | The slot flag to check against. |
| roleIndex | luaindex:nilable | The role index to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isUnlocked | bool | True if the perk is unlocked, false otherwise. |

## Example

No examples found in call sites.
