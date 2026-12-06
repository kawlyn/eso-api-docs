+++
title = "CanAbandonJournalQuest"
api_version = "101051"
category = "General"
+++

# CanAbandonJournalQuest

Checks whether a quest in the journal can be abandoned.

## Signature

```lua
CanAbandonJournalQuest(*luaindex* _journalQuestIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canAbandon | bool | True if the quest can be abandoned, false otherwise. |

## Example

```lua
if CanAbandonJournalQuest(1) then
    print("This quest can be abandoned.")
end
