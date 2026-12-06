+++
title = "GetAmountRepairKitWouldRepairItem"
api_version = "101051"
category = "General"
+++

# GetAmountRepairKitWouldRepairItem

Calculates the amount of condition a specific repair kit would restore to an item.

## Signature

```lua
GetAmountRepairKitWouldRepairItem(*[Bag|#Bag]* _itemToRepairBagId_, *integer* _itemToRepairSlotIndex_, *[Bag|#Bag]* _repairKitToConsumeBagId_, *integer* _repairKitToConsumeSlotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemToRepairBagId | [Bag|#Bag] | The bag ID of the item to repair. |
| itemToRepairSlotIndex | integer | The slot index of the item to repair. |
| repairKitToConsumeBagId | [Bag|#Bag] | The bag ID of the repair kit to consume. |
| repairKitToConsumeSlotIndex | integer | The slot index of the repair kit to consume. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| amountRepaired | integer | The amount of condition the repair kit would restore. |

## Example

```lua
local conditionToAdd = GetAmountRepairKitWouldRepairItem(itemBagId, itemSlotIndex, repairKitBagId, repairKitSlotIndex)
