+++
title = "GetQuestConditionItemInfo"
api_version = "101051"
category = "General"
+++

# GetQuestConditionItemInfo

Returns item information for a specific quest condition, including item ID, material ID, crafting type, and item quality.

## Signature

```lua
GetQuestConditionItemInfo(*luaindex* _journalQuestIndex_, *luaindex* _stepIndex_, *luaindex* _conditionIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | Index of the quest in the journal. |
| stepIndex | luaindex | Index of the quest step. |
| conditionIndex | luaindex | Index of the condition within the step. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemId | integer | The ID of the item. |
| materialItemId | integer | The ID of the material. |
| craftingType | [TradeskillType|#TradeskillType] | The type of crafting required for the condition. |
| itemQuality | [ItemQuality|#ItemQuality] | The quality of the item. |

## Example

```lua
local itemId, materialItemId, craftingType, itemQuality = GetQuestConditionItemInfo(journalQuestIndex, stepIndex, conditionIndex)
