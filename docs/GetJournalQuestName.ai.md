+++
title = "GetJournalQuestName"
api_version = "101051"
category = "General"
+++

# GetJournalQuestName

Returns the name of the quest at the specified journal index.

## Signature

```lua
GetJournalQuestName(*luaindex* _journalQuestIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| questName | string | The name of the quest. |

## Example

```lua
local name = GetJournalQuestName(1)
