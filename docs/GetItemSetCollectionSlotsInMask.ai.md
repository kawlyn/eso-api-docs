+++
title = "GetItemSetCollectionSlotsInMask"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetItemSetCollectionSlotsInMask

Returns a table of slot IDs that are set in the provided bitmask.

## Signature

```lua
* GetItemSetCollectionSlotsInMask(*[ItemSetCollectionSlot_id64|#ItemSetCollectionSlot_id64]* _slotMask_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| slotMask | [ItemSetCollectionSlot_id64|#ItemSetCollectionSlot_id64] | A bitmask of collection slots to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| slot | [ItemSetCollectionSlot_id64|#ItemSetCollectionSlot_id64] | A table of slot IDs that are set in the mask. |

## Example

```lua
local slotsJustUnlocked = { GetItemSetCollectionSlotsInMask(0x1) }
