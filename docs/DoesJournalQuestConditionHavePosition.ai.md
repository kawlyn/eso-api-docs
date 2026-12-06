+++
title = "DoesJournalQuestConditionHavePosition"
api_version = "101051"
category = "General"
+++

# DoesJournalQuestConditionHavePosition

Checks if a specific journal quest condition has a position.

## Signature

```lua
DoesJournalQuestConditionHavePosition(*luaindex* _journalQuestIndex_, *luaindex* _stepIndex_, *luaindex* _conditionIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the journal quest. |
| stepIndex | luaindex | The index of the step within the quest. |
| conditionIndex | luaindex | The index of the condition within the step. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasPosition | bool | True if the condition has a position, false otherwise. |

## Example

No examples found in call sites.
