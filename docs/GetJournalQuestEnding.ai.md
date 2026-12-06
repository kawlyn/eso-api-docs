+++
title = "GetJournalQuestEnding"
api_version = "101051"
category = "General"
+++

# GetJournalQuestEnding

Retrieves text strings related to the ending of a quest in the journal.

## Signature

```lua
GetJournalQuestEnding(luaindex journalQuestIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| goal | string | The goal condition text. |
| dialog | string | The dialog text. |
| confirmComplete | string | The text for confirming quest completion. |
| declineComplete | string | The text for declining quest completion. |
| backgroundText | string | The background text for the quest step. |
| journalStepText | string | The text for the journal step. |

## Example

```lua
local goal, dialog, confirmComplete, declineComplete, backgroundText, journalStepText = GetJournalQuestEnding(journalQuestIndex)
