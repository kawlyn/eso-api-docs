+++
title = "GetItemSetCollectionPieceItemLink"
api_version = "101051"
category = "General"
+++

# GetItemSetCollectionPieceItemLink

Returns the item link for a specific item set collection piece.

## Signature

```lua
GetItemSetCollectionPieceItemLink(*integer* _pieceId_, *[LinkStyle|#LinkStyle]* _linkStyle_, *[ItemTraitType|#ItemTraitType]* _traitType_, *[ItemQuality|#ItemQuality]:nilable* _upgradeItemFunctionalQuality_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| pieceId | integer | The ID of the item set collection piece. |
| linkStyle | [LinkStyle|#LinkStyle] | The style of the item link. |
| traitType | [ItemTraitType|#ItemTraitType] | The trait type of the item. |
| upgradeItemFunctionalQuality | [ItemQuality|#ItemQuality]:nilable | The functional quality of the upgrade item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string for the collection piece. |

## Example

```lua
local link = GetItemSetCollectionPieceItemLink(pieceId, LINK_STYLE_DEFAULT, ITEM_TRAIT_TYPE_NONE)
