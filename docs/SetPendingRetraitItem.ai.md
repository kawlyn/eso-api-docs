+++
title = "SetPendingRetraitItem"
api_version = "101051"
category = "General"
+++

# SetPendingRetraitItem

Sets the pending retrait item on a tooltip control.

## Signature

```lua
SetPendingRetraitItem(*[Bag|#Bag]* _bagIndex_, *integer* _slotIndex_, *[ItemTraitType|#ItemTraitType]* _pendingTrait_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagIndex | Bag | The bag index of the item. |
| slotIndex | integer | The slot index of the item. |
| pendingTrait | ItemTraitType | The item trait type to apply. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
resultTooltip:SetPendingRetraitItem(BAG_BACKPACK, 1, ITEM_TRAIT_TYPE_IMPROVEMENT)
