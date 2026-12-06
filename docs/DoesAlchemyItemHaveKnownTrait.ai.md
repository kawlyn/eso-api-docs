+++
title = "DoesAlchemyItemHaveKnownTrait"
api_version = "101051"
category = "General"
+++

# DoesAlchemyItemHaveKnownTrait

Checks if the item in the specified reagent slot has the specified trait ID.

## Signature

```lua
DoesAlchemyItemHaveKnownTrait([Bag|#Bag] reagentBagId, integer reagentSlotIndex, integer traitId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| reagentBagId | [Bag|#Bag] | The bag ID containing the reagent. |
| reagentSlotIndex | integer | The slot index of the reagent. |
| traitId | integer | The trait ID to check for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isKnown | bool | True if the item has the trait, false otherwise. |

## Example

```lua
local hasTrait = DoesAlchemyItemHaveKnownTrait(bagId, slotIndex, traitId)
