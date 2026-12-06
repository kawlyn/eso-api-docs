+++
title = "GetAmountSoulGemWouldChargeItem"
api_version = "101051"
category = "General"
+++

# GetAmountSoulGemWouldChargeItem

Calculates the amount of charge a specific soul gem would provide to a target item.

## Signature

```lua
GetAmountSoulGemWouldChargeItem(*[Bag|#Bag]* _itemToChargeBagId_, *integer* _itemToChargeSlotIndex_, *[Bag|#Bag]* _soulGemToConsumeBagId_, *integer* _soulGemToConsumeSlotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemToChargeBagId | [Bag|#Bag] | The bag ID of the item to be charged. |
| itemToChargeSlotIndex | integer | The slot index of the item to be charged. |
| soulGemToConsumeBagId | [Bag|#Bag] | The bag ID of the soul gem to be consumed. |
| soulGemToConsumeSlotIndex | integer | The slot index of the soul gem to be consumed. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| chargeAmount | integer | The amount of charge the soul gem would add to the item. |

## Example

```lua
local chargesToAdd = GetAmountSoulGemWouldChargeItem(itemBagId, itemSlotIndex, soulGemBagId, soulGemSlotIndex)
