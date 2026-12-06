+++
title = "ShareQuest"
api_version = "101051"
category = "General"
+++

# ShareQuest

Shares the specified quest with other players.

## Signature

```lua
ShareQuest(*luaindex* _journalQuestIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest to share. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local questIndex = header.m_Data:GetJournalIndex()
QUEST_JOURNAL_MANAGER:ShareQuest(questIndex)
