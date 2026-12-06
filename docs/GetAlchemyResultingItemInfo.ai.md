+++
title = "GetAlchemyResultingItemInfo"
api_version = "101051"
category = "General"
+++

# GetAlchemyResultingItemInfo

Returns information about the item created by alchemically combining a solvent and two reagents.

## Signature

```lua
GetAlchemyResultingItemInfo(*[Bag|#Bag]* _solventBagId_, *integer* _solventSlotIndex_, *[Bag|#Bag]* _reagent1BagId_, *integer* _reagent1SlotIndex_, *[Bag|#Bag]* _reagent2BagId_, *integer* _reagent2SlotIndex_, *[Bag|#Bag]:nilable* _reagent3BagId_, *integer:nilable* _reagent3SlotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| solventBagId | [Bag|#Bag] | Bag ID containing the solvent. |
| solventSlotIndex | integer | Slot index of the solvent. |
| reagent1BagId | [Bag|#Bag] | Bag ID containing the first reagent. |
| reagent1SlotIndex | integer | Slot index of the first reagent. |
| reagent2BagId | [Bag|#Bag] | Bag ID containing the second reagent. |
| reagent2SlotIndex | integer | Slot index of the second reagent. |
| reagent3BagId | [Bag|#Bag]:nilable | Bag ID containing the optional third reagent. |
| reagent3SlotIndex | integer:nilable | Slot index of the optional third reagent. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | Name of the resulting item. |
| icon | textureName | Icon texture of the resulting item. |
| stack | integer | Stack size of the resulting item. |
| sellPrice | integer | Sell price of the resulting item. |
| meetsUsageRequirement | bool | Whether the resulting item meets usage requirements. |
| equipType | [EquipType|#EquipType] | Equip type of the resulting item. |
| itemStyleId | integer | Item style ID of the resulting item. |
| displayQuality | [ItemDisplayQuality|#ItemDisplayQuality] | Display quality of the resulting item. |
| prospectiveAlchemyResult | [ProspectiveAlchemyResult|#ProspectiveAlchemyResult] | Prospective alchemy result data. |

## Example

No examples found in call sites.
