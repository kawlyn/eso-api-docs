+++
title = "GetRearchLineInfoFromRetraitItem"
api_version = "101051"
category = "General"
+++

# GetResearchLineInfoFromRetraitItem

Retrieves the crafting type and research line name for a retrait item based on its bag and slot index.

## Signature

```lua
GetResearchLineInfoFromRetraitItem(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| craftingType | [TradeskillType|#TradeskillType] | The crafting type associated with the item. |
| researchLineName | string | The name of the research line. |

## Example

```lua
local craftingType, researchLineName = GetResearchLineInfoFromRetraitItem(bagId, slotIndex)
local tradeskillName = GetCraftingSkillName(craftingType)
