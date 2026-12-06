+++
title = "GetJournalQuestLevel"
api_version = "101051"
category = "General"
+++

# GetJournalQuestLevel

Returns the level of the quest at the specified journal index.

## Signature

```lua
GetJournalQuestLevel(*luaindex* _journalQuestIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The level of the quest. |

## Example

```lua
local level = GetJournalQuestLevel(questIndex)
