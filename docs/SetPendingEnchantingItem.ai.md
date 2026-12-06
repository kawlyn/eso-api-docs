+++
title = "SetPendingEnchantingItem"
api_version = "101051"
category = "General"
+++

# SetPendingEnchantingItem

Sets the pending enchanting item data for a tooltip, including the bag and slot indices for potency, essence, and aspect runes.

## Signature

```lua
SetPendingEnchantingItem(*[Bag|#Bag]* _potencyRuneBagId_, *integer* _potencyRuneSlotIndex_, *[Bag|#Bag]* _essenceRuneBagId_, *integer* _essenceRuneSlotIndex_, *[Bag|#Bag]* _aspectRuneBagId_, *integer* _aspectRuneSlotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| potencyRuneBagId | [Bag|#Bag] | Bag ID for the potency rune. |
| potencyRuneSlotIndex | integer | Slot index for the potency rune. |
| essenceRuneBagId | [Bag|#Bag] | Bag ID for the essence rune. |
| essenceRuneSlotIndex | integer | Slot index for the essence rune. |
| aspectRuneBagId | [Bag|#Bag] | Bag ID for the aspect rune. |
| aspectRuneSlotIndex | integer | Slot index for the aspect rune. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
self.resultTooltip:SetPendingEnchantingItem(self:GetAllCraftingBagAndSlots())
