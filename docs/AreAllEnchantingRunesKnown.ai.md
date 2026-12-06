+++
title = "AreAllEnchantingRunesKnown"
api_version = "101051"
category = "General"
+++

# AreAllEnchantingRunesKnown

Checks if the player knows all the runes used in an enchanting recipe based on the provided bag and slot indices for potency, essence, and aspect runes.

## Signature

```lua
AreAllEnchantingRunesKnown([Bag|#Bag] potencyRuneBagId, integer potencyRuneSlotIndex, [Bag|#Bag] essenceRuneBagId, integer essenceRuneSlotIndex, [Bag|#Bag] aspectRuneBagId, integer aspectRuneSlotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| potencyRuneBagId | [Bag|#Bag] | The bag ID containing the potency rune. |
| potencyRuneSlotIndex | integer | The slot index of the potency rune. |
| essenceRuneBagId | [Bag|#Bag] | The bag ID containing the essence rune. |
| essenceRuneSlotIndex | integer | The slot index of the essence rune. |
| aspectRuneBagId | [Bag|#Bag] | The bag ID containing the aspect rune. |
| aspectRuneSlotIndex | integer | The slot index of the aspect rune. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isKnown | bool | Returns true if the player knows all the runes; otherwise, returns false. |

## Example

```lua
if maxIterations > 1 and not AreAllEnchantingRunesKnown(self:GetAllCraftingBagAndSlots()) then
    return 1
end
