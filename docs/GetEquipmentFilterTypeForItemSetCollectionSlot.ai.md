+++
title = "GetEquipmentFilterTypeForItemSetCollectionSlot"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetEquipmentFilterTypeForItemSetCollectionSlot

Returns the equipment filter type for a specific item set collection slot.

## Signature

```lua
GetEquipmentFilterTypeForItemSetCollectionSlot(*[ItemSetCollectionSlot_id64|#ItemSetCollectionSlot_id64]* _slot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| slot | [ItemSetCollectionSlot_id64|#ItemSetCollectionSlot_id64] | The item set collection slot to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| equipmentFilterType | [EquipmentFilterType|#EquipmentFilterType] | The equipment filter type for the specified slot. |

## Example

```lua
local filterType = GetEquipmentFilterTypeForItemSetCollectionSlot(slot)
