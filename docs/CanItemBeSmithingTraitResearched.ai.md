+++
title = "CanItemBeSmithingTraitResearched"
api_version = "101051"
category = "General"
+++

# CanItemBeSmithingTraitResearched

Checks if a specific trait on an item slot can be researched for a given crafting type.

## Signature

```lua
CanItemBeSmithingTraitResearched(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *[TradeskillType|#TradeskillType]* _craftingSkillType_, *luaindex* _researchLineIndex_, *luaindex* _traitIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index of the item. |
| craftingSkillType | [TradeskillType|#TradeskillType] | The crafting type (e.g., Smithing). |
| researchLineIndex | luaindex | The index of the research line. |
| traitIndex | luaindex | The index of the trait to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBeResearched | bool | True if the trait can be researched, false otherwise. |

## Example

```lua
local canResearch = CanItemBeSmithingTraitResearched(INVENTORY_BACKPACK, 1, CRAFTING_TYPE_SMITHING, 0, 0)
