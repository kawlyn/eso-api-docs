+++
title = "CanItemBeRefined"
api_version = "101051"
category = "General"
+++

# CanItemBeRefined

Checks if an item in a specific bag slot can be refined for a specified crafting skill.

## Signature

```lua
CanItemBeRefined(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *[TradeskillType|#TradeskillType]* _craftingSkillType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index of the item. |
| craftingSkillType | [TradeskillType|#TradeskillType] | The specific crafting skill type to check for refinement eligibility. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canItemBeRefined | bool | True if the item can be refined, false otherwise. |

## Example

```lua
local canRefine = CanItemBeRefined(bagId, slotIndex, GetCraftingInteractionType())
