+++
title = "ResearchSmithingTrait"
api_version = "101051"
category = "General"
+++

# ResearchSmithingTrait

Triggers the research process for a specific smithing trait item in the inventory.

## Signature

```lua
ResearchSmithingTrait(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item to research. |
| slotIndex | integer | The slot index of the item to research. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ResearchSmithingTrait(bagId, slotIndex)
