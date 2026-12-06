+++
title = "GetItemCraftingInfo"
api_version = "101051"
category = "General"
+++

# GetItemCraftingInfo

Returns crafting information for an item in a specific bag and slot.

## Signature

```lua
GetItemCraftingInfo(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag](#Bag) | The bag identifier. |
| slotIndex | integer | The slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| usedInCraftingType | [TradeskillType](#TradeskillType) | The tradeskill type associated with the item. |
| itemType | [ItemType](#ItemType) | The crafting sub-item type or rune type of the item. |
| extraInfo1 | integer:nilable | Additional crafting information. |
| extraInfo2 | integer:nilable | Additional crafting information. |
| extraInfo3 | integer:nilable | Additional crafting information. |

## Example

```lua
local usedInCraftingType, _, runeType, rankRequirement, rarityRequirement = GetItemCraftingInfo(bagId, slotIndex)
if usedInCraftingType == CRAFTING_TYPE_ENCHANTING then
    -- Check requirements
end
