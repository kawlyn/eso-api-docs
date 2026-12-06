+++
title = "GetEnchantingResultingItemInfo"
api_version = "101051"
category = "General"
+++

# GetEnchantingResultingItemInfo

Returns information about the item created by combining the specified enchanting runes.

## Signature

```lua
GetEnchantingResultingItemInfo(*[Bag|#Bag]* _potencyRuneBagId_, *integer* _potencyRuneSlotIndex_, *[Bag|#Bag]* _essenceRuneBagId_, *integer* _essenceRuneSlotIndex_, *[Bag|#Bag]* _aspectRuneBagId_, *integer* _aspectRuneSlotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| potencyRuneBagId | [Bag|#Bag] | Bag ID containing the potency rune. |
| potencyRuneSlotIndex | integer | Slot index of the potency rune. |
| essenceRuneBagId | [Bag|#Bag] | Bag ID containing the essence rune. |
| essenceRuneSlotIndex | integer | Slot index of the essence rune. |
| aspectRuneBagId | [Bag|#Bag] | Bag ID containing the aspect rune. |
| aspectRuneSlotIndex | integer | Slot index of the aspect rune. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | Name of the resulting item. |
| icon | textureName | Icon texture of the resulting item. |
| stack | integer | Stack size of the resulting item. |
| sellPrice | integer | Sell price of the resulting item. |
| meetsUsageRequirement | bool | Whether the resulting item meets usage requirements. |
| displayQuality | [ItemDisplayQuality|#ItemDisplayQuality] | Display quality of the resulting item. |

## Example

```lua
local _, icon = GetEnchantingResultingItemInfo(potencyRuneBagId, potencyRuneSlotIndex, essenceRuneBagId, essenceRuneSlotIndex, aspectRuneBagId, aspectRuneSlotIndex)
