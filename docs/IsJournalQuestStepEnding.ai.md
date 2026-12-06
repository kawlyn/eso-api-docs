+++
title = "IsJournalQuestStepEnding"
api_version = "101051"
category = "General"
+++

# IsJournalQuestStepEnding

Checks if a specific quest step is ending.

## Signature

```lua
IsJournalQuestStepEnding(*luaindex* _journalQuestIndex_, *luaindex* _stepIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |
| stepIndex | luaindex | The index of the step within the quest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isEnding | bool | True if the step is ending, false otherwise. |

## Example

```lua
if IsJournalQuestStepEnding(questIndex, stepIndex) then
    -- Logic to handle the ending step
end
