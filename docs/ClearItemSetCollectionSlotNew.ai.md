+++
title = "ClearItemSetCollectionSlotNew"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# ClearItemSetCollectionSlotNew

Clears the new status of an item set collection slot.

## Signature

```lua
ClearItemSetCollectionSlotNew(integer itemSetId, [ItemSetCollectionSlot_id64|#ItemSetCollectionSlot_id64] slot, bool sendUpdate)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The ID of the item set. |
| slot | [ItemSetCollectionSlot_id64|#ItemSetCollectionSlot_id64] | The slot ID of the item set collection. |
| sendUpdate | bool | A flag indicating whether to send an update. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local itemSetId = 123
local slot = 456
local sendUpdate = true
ClearItemSetCollectionSlotNew(itemSetId, slot, sendUpdate)
