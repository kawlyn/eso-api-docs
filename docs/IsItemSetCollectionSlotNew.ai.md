+++
title = "IsItemSetCollectionSlotNew"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsItemSetCollectionSlotNew

Checks if a specific item set collection slot is new.

## Signature

```lua
IsItemSetCollectionSlotNew(*integer* _itemSetId_, *[ItemSetCollectionSlot_id64|#ItemSetCollectionSlot_id64]* _slot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The ID of the item set. |
| slot | [ItemSetCollectionSlot_id64|#ItemSetCollectionSlot_id64] | The specific slot to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isNew | bool | True if the slot is new, false otherwise. |

## Example

```lua
local isNew = IsItemSetCollectionSlotNew(12345, 67890)
