+++
title = "RequestJournalQuestConditionAssistance"
api_version = "101051"
category = "General"
+++

# RequestJournalQuestConditionAssistance

Requests assistance for a specific quest condition and returns a task ID.

## Signature

```lua
RequestJournalQuestConditionAssistance(*luaindex* _journalQuestIndex_, *luaindex* _stepIndex_, *luaindex* _conditionIndex_)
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
| taskId | integer:nilable | None |

## Example

```lua
local taskId = RequestJournalQuestConditionAssistance(journalQuestIndex, stepIndex, conditionIndex)
if taskId then
    self.taskIdToConditionData[taskId] = conditionData
end
