+++
title = "GetQuestConditionQuestItemId"
api_version = "101051"
category = "General"
+++

# GetQuestConditionQuestItemId

Retrieves the item ID associated with a specific condition in the quest journal.

## Signature

```lua
GetQuestConditionQuestItemId(*luaindex* _journalQuestIndex_, *luaindex* _stepIndex_, *luaindex* _conditionIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | None |
| stepIndex | luaindex | None |
| conditionIndex | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| questItemId | integer | None |

## Example

```lua
local questItemId
if slot.toolIndex then
    questItemId = GetQuestToolQuestItemId(slot.questIndex, slot.toolIndex)
else
    questItemId = GetQuestConditionQuestItemId(slot.questIndex, slot.stepIndex, slot.conditionIndex)
end
