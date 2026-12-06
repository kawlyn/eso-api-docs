+++
title = "GetSmithingImprovedItemInfo"
api_version = "101051"
category = "General"
+++

# GetSmithingImprovedItemInfo

Returns information about the item resulting from a Smithing improvement action.

## Signature

```lua
GetSmithingImprovedItemInfo(*[Bag|#Bag]* _itemToImproveBagId_, *integer* _itemToImproveSlotIndex_, *[TradeskillType|#TradeskillType]* _craftingSkillType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemToImproveBagId | [Bag|#Bag] | Bag ID of the item to improve. |
| itemToImproveSlotIndex | integer | Slot index of the item to improve. |
| craftingSkillType | [TradeskillType|#TradeskillType] | Type of crafting skill used for improvement. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemName | string | Name of the improved item. |
| icon | textureName | Icon texture of the improved item. |
| sellPrice | integer | Sell price of the improved item. |
| meetsUsageRequirement | bool | Whether the improved item meets usage requirements. |
| equipType | [EquipType|#EquipType] | Equip type of the improved item. |
| itemStyleId | integer | Style ID of the improved item. |
| functionalQuality | [ItemQuality|#ItemQuality] | Functional quality level of the improved item. |
| displayQuality | [ItemDisplayQuality|#ItemDisplayQuality] | Display quality level of the improved item. |

## Example

```lua
local _, icon = GetSmithingImprovedItemInfo(bagId, slotIndex, CRAFTING_TYPE_BLACKSMITHING)
