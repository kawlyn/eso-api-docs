+++
title = "GetJournalQuestRepeatType"
api_version = "101051"
category = "General"
+++

# GetJournalQuestRepeatType

Returns the repeatable type of a journal quest.

## Signature

```lua
GetJournalQuestRepeatType(*luaindex* _journalQuestIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the journal quest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| repeatType | [QuestRepeatableType|#QuestRepeatableType] | The repeatable type of the journal quest. |

## Example

```lua
local repeatableType = GetJournalQuestRepeatType(journalQuestIndex)
if repeatableType ~= QUEST_REPEAT_NOT_REPEATABLE then
    -- Quest is repeatable
end
