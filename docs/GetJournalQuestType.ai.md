+++
title = "GetJournalQuestType"
api_version = "101051"
category = "General"
+++

# GetJournalQuestType

Returns the type of a quest in the journal based on the provided index.

## Signature

```lua
GetJournalQuestType(*luaindex* _journalQuestIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| type | QuestType | The type of the quest (e.g., Main Story, Writ, Dungeon). |

## Example

```lua
local questType = GetJournalQuestType(questIndex)
