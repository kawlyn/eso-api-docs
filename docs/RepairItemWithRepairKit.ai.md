+++
title = "RepairItemWithRepairKit"
api_version = "101051"
category = "General"
+++

# RepairItemWithRepairKit

Repairs an item using a repair kit from the specified bags and slots.

## Signature

```lua
RepairItemWithRepairKit(*[Bag|#Bag]* _itemToRepairBagId_, *integer* _itemToRepairSlotIndex_, *[Bag|#Bag]* _repairKitToConsumeBagId_, *integer* _repairKitToConsumeSlotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemToRepairBagId | [Bag|#Bag] | Bag ID of the item to repair. |
| itemToRepairSlotIndex | integer | Slot index of the item to repair. |
| repairKitToConsumeBagId | [Bag|#Bag] | Bag ID of the repair kit to consume. |
| repairKitToConsumeSlotIndex | integer | Slot index of the repair kit to consume. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RepairItemWithRepairKit(self.currentBag, self.currentIndex, selectedData.bag, selectedData.index)
