+++
title = "RequestItemReconstruction"
api_version = "101051"
category = "General"
+++

# RequestItemReconstruction

Initiates the reconstruction of an item with specific traits, qualities, and currency types within the Retrait Station UI.

## Signature

```lua
RequestItemReconstruction(*integer* _itemDefId_, *[ItemTraitType|#ItemTraitType]* _itemTrait_, *[ItemQuality|#ItemQuality]* _itemQuality_, *[CurrencyType|#CurrencyType]* _currencyType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemDefId | integer | The item definition ID to reconstruct. |
| itemTrait | [ItemTraitType|#ItemTraitType] | The trait type to apply during reconstruction. |
| itemQuality | [ItemQuality|#ItemQuality] | The quality level to apply during reconstruction. |
| currencyType | [CurrencyType|#CurrencyType] | The currency type used to pay for the reconstruction. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local pieceId = 12345
local traitType = ITEM_TRAIT_TYPE_ARMOR_WEIGHT_CLASS_LIGHT
local quality = ITEM_QUALITY_RARE
local currencyType = CURRENCY_TYPE_GOLD

return RequestItemReconstruction(pieceId, traitType, quality, currencyType)
