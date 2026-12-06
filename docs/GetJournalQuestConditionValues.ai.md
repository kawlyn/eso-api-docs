+++
title = "GetJournalQuestConditionValues"
api_version = "101051"
category = "General"
+++

# GetJournalQuestConditionValues

Retrieves the current value, maximum value, and state flags for a specific quest condition.

## Signature

```lua
GetJournalQuestConditionValues(*luaindex* _journalQuestIndex_, *luaindex* _stepIndex_, *luaindex* _conditionIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | Index of the journal quest. |
| stepIndex | luaindex | Index of the step within the quest. |
| conditionIndex | luaindex | Index of the condition within the step. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| current | integer | The current value of the condition. |
| max | integer | The maximum value required to complete the condition. |
| isFailCondition | bool | True if the condition is a failure condition. |
| isComplete | bool | True if the condition is currently met. |
| isCreditShared | bool | True if the credit for this condition is shared with the group. |
| isVisible | bool | True if the condition is visible to the player. |

## Example

```lua
local currentValue, maximumValue, isFailCondition, isComplete, isGroupCreditShared = GetJournalQuestConditionValues(journalQuestIndex, stepIndex, conditionIndex)
if not isFailCondition and isComplete then
    -- Logic to handle completion
end
