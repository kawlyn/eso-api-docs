+++
title = "GetJournalQuestStepInfo"
api_version = "101051"
category = "General"
+++

# GetJournalQuestStepInfo

Retrieves information about a specific step within a journal quest, including text, visibility status, and condition count.

## Signature

```lua
GetJournalQuestStepInfo(*luaindex* _journalQuestIndex_, *luaindex* _stepIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the journal quest. |
| stepIndex | luaindex | The index of the step within the quest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| journalText | string | The journal text for the step. |
| visibility | [QuestStepVisibility|#QuestStepVisibility]:nilable | The visibility status of the step. |
| comparisonType | [QuestStepComparisonType|#QuestStepComparisonType] | The comparison type of the step. |
| trackerOverrideText | string | The text used to override the tracker display. |
| numConditions | integer | The number of conditions associated with the step. |

## Example

```lua
local numSteps = GetJournalQuestNumSteps(questIndex)
for stepIndex = 1, numSteps do
    local journalText, visibility, comparisonType, trackerOverrideText, numConditions = GetJournalQuestStepInfo(questIndex, stepIndex)
    -- Logic to handle the step information
end
