+++
title = "GetJournalQuestNumSteps"
api_version = "101051"
category = "General"
+++

# GetJournalQuestNumSteps

Returns the number of steps for a quest in the journal.

## Signature

```lua
GetJournalQuestNumSteps(journalQuestIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSteps | integer | The number of steps for the specified quest. |

## Example

```lua
local numSteps = GetJournalQuestNumSteps(questIndex)
