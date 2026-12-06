+++
title = "RequestItemTraitChange"
api_version = "101051"
category = "General"
+++

# RequestItemTraitChange

Requests a change to the trait of an item in a specific bag and slot.

## Signature

```lua
RequestItemTraitChange(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *[ItemTraitType|#ItemTraitType]* _itemTrait_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID of the item. |
| slotIndex | integer | The slot index of the item. |
| itemTrait | [ItemTraitType|#ItemTraitType] | The trait type to request a change for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RequestItemTraitChange(bagId, slotIndex, itemTrait)
