+++
title = "GetJournalQuestInfo"
api_version = "101051"
category = "General"
+++

# GetJournalQuestInfo

Retrieves detailed information about a quest in the journal, such as its name, current step, completion status, and type.

## Signature

```lua
GetJournalQuestInfo(*luaindex* _journalQuestIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| questName | string | The name of the quest. |
| backgroundText | string | The background text associated with the quest. |
| activeStepText | string | The text of the currently active step. |
| activeStepType | integer | The type of the currently active step. |
| activeStepTrackerOverrideText | string | The text used to override the tracker display for the active step. |
| completed | bool | True if the quest is completed. |
| tracked | bool | True if the quest is tracked. |
| questLevel | integer | The level of the quest. |
| pushed | bool | True if the quest is pushed. |
| questType | integer | The type of the quest. |
| zoneDisplayType | [ZoneDisplayType|#ZoneDisplayType] | The display type of the quest's zone. |

## Example

```lua
local questName, backgroundText, activeStepText, activeStepType, activeStepTrackerOverrideText, completed, tracked, questLevel, pushed, questType, zoneDisplayType = GetJournalQuestInfo(questIndex)
