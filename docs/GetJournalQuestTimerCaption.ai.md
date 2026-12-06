+++
title = "GetJournalQuestTimerCaption"
api_version = "101051"
category = "General"
+++

# GetJournalQuestTimerCaption

Returns the caption text for a quest timer based on the provided journal quest index.

## Signature

```lua
GetJournalQuestTimerCaption(*luaindex* _journalQuestIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the journal quest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| caption | string | The caption text for the quest timer. |

## Example

```lua
local caption = GetJournalQuestTimerCaption(1)
