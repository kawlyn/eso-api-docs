+++
title = "IsItemTraitKnownForRetraitResult"
api_version = "101051"
category = "General"
+++

# IsItemTraitKnownForRetraitResult

Checks whether a specific item trait is known for a given item slot.

## Signature

```lua
IsItemTraitKnownForRetraitResult(bagId, slotIndex, pendingTrait)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID of the item. |
| slotIndex | integer | The slot index of the item. |
| pendingTrait | [ItemTraitType|#ItemTraitType] | The trait type to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isKnown | bool | True if the trait is known for the item, false otherwise. |

## Example

```lua
local knownTrait = IsItemTraitKnownForRetraitResult(bag, slot, trait)
if knownTrait then
    -- Logic to enable the trait entry
end
