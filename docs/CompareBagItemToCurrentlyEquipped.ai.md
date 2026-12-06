+++
title = "CompareBagItemToCurrentlyEquipped"
api_version = "101051"
category = "General"
+++

# CompareBagItemToCurrentlyEquipped

Compares an item in a specific bag slot to the item currently equipped in a specified equipment slot and returns the derived stat and the difference in value.

## Signature

```lua
CompareBagItemToCurrentlyEquipped(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *[EquipSlot|#EquipSlot]* _equipSlot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The ID of the bag containing the item to compare. |
| slotIndex | integer | The index of the slot within the specified bag. |
| equipSlot | [EquipSlot|#EquipSlot] | The equipment slot to compare against. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| derivedStat | [DerivedStats|#DerivedStats] | The derived stat being compared. |
| statDelta | integer | The difference in value between the equipped item and the item in the bag. |

## Example

```lua
local statDeltaLookup = ZO_GetStatDeltaLookupFromItemComparisonReturns(CompareBagItemToCurrentlyEquipped(bagId, slotId, comparisonSlot))
