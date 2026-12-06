+++
title = "ChargeItemWithSoulGem"
api_version = "101051"
category = "General"
+++

# ChargeItemWithSoulGem

Charges an item with the soul from a soul gem.

## Signature

```lua
ChargeItemWithSoulGem([Bag|#Bag] itemToChargeBagId, integer itemToChargeSlotIndex, [Bag|#Bag] soulGemToConsumeBagId, integer soulGemToConsumeSlotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemToChargeBagId | [Bag|#Bag] | The bag containing the item to be charged. |
| itemToChargeSlotIndex | integer | The slot index of the item to be charged. |
| soulGemToConsumeBagId | [Bag|#Bag] | The bag containing the soul gem to consume. |
| soulGemToConsumeSlotIndex | integer | The slot index of the soul gem to consume. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ChargeItemWithSoulGem(INVENTORY_BACKPACK, 1, INVENTORY_BACKPACK, 5)
