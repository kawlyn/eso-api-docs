+++
title = "GetJournalQuestIsComplete"
api_version = "101051"
category = "General"
+++

# GetJournalQuestIsComplete

Returns whether the specified journal quest is complete.

## Signature

```lua
GetJournalQuestIsComplete(*luaindex* _journalQuestIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the journal quest to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| completed | bool | True if the quest is complete, otherwise false. |

## Example

```lua
if GetJournalQuestIsComplete(questIndex) then
    -- Quest is complete
end
