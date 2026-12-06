+++
title = "GetJournalQuestNumConditions"
api_version = "101051"
category = "General"
+++

# GetJournalQuestNumConditions

Returns the number of conditions for a specific quest step.

## Signature

```lua
GetJournalQuestNumConditions(*luaindex* _journalQuestIndex_, *luaindex* _stepIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest. |
| stepIndex | luaindex | The index of the quest step. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| conditionCount | integer | The number of conditions for the specified quest step. |

## Example

```lua
for stepIndex = QUEST_MAIN_STEP_INDEX, GetJournalQuestNumSteps(journalIndex) do
    for conditionIndex = 1, GetJournalQuestNumConditions(journalIndex, stepIndex) do
        -- Process each condition
    end
end
