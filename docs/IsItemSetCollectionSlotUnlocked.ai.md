+++
title = "IsItemSetCollectionSlotUnlocked"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsItemSetCollectionSlotUnlocked

Checks whether a specific slot in an item set collection is unlocked.

## Signature

```lua
IsItemSetCollectionSlotUnlocked(*integer* _itemSetId_, *[ItemSetCollectionSlot_id64|#ItemSetCollectionSlot_id64]* _slot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The ID of the item set. |
| slot | [ItemSetCollectionSlot_id64|#ItemSetCollectionSlot_id64] | The specific slot to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isUnlocked | bool | True if the slot is unlocked, false otherwise. |

## Example

```lua
local isUnlocked = IsItemSetCollectionSlotUnlocked(itemSetId, slot)
