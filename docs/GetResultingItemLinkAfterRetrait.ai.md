+++
title = "GetResultingItemLinkAfterRetrait"
api_version = "101051"
category = "General"
+++

# GetResultingItemLinkAfterRetrait

Returns the item link string after applying a specific trait to an item in a given slot.

## Signature

```lua
GetResultingItemLinkAfterRetrait(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *[ItemTraitType|#ItemTraitType]* _pendingTrait_, *[LinkStyle|#LinkStyle]* _linkStyle_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag] | The bag ID of the item. |
| slotIndex | integer | The slot index of the item. |
| pendingTrait | [ItemTraitType] | The trait type to apply. |
| linkStyle | [LinkStyle] | The style of the link to return. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The resulting item link string after applying the trait. |

## Example

```lua
local resultItemLink = GetResultingItemLinkAfterRetrait(bagId, slotIndex, traitData.trait)
