+++
title = "GetQuestConditionMasterWritInfo"
api_version = "101051"
category = "General"
+++

# GetQuestConditionMasterWritInfo

Retrieives information about a specific condition in a Master Writ quest, including item details and crafting type.

## Signature

```lua
GetQuestConditionMasterWritInfo(luaindex journalQuestIndex, luaindex stepIndex, luaindex conditionIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |
| stepIndex | luaindex | The index of the quest step. |
| conditionIndex | luaindex | The index of the condition within the step. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemId | integer:nilable | The ID of the item required. |
| materialItemId | integer:nilable | The ID of the material required. |
| craftingType | [TradeskillType|#TradeskillType]:nilable | The type of crafting required. |
| itemQuality | [ItemQuality|#ItemQuality]:nilable | The quality level of the item. |
| itemTemplateId | integer:nilable | The template ID of the item. |
| itemSetId | integer:nilable | The ID of the item set. |
| itemTraitType | [ItemTraitType|#ItemTraitType]:nilable | The type of trait on the item. |
| itemStyleId | integer:nilable | The ID of the item style. |
| encodedAlchemyTraits | integer:nilable | Encoded traits for alchemy. |

## Example

```lua
local itemId, materialItemId, craftingType, itemQuality, itemTemplateId, itemSetId, itemTraitType, itemStyleId, encodedAlchemyTraits = GetQuestConditionMasterWritInfo(questInfo.questIndex, QUEST_MAIN_STEP_INDEX, conditionIndex)
