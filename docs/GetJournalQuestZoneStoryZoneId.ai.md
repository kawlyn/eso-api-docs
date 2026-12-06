+++
title = "GetJournalQuestZoneStoryZoneId"
api_version = "101051"
category = "General"
+++

# GetJournalQuestZoneStoryZoneId

Returns the story zone ID associated with a quest in the journal.

## Signature

```lua
GetJournalQuestZoneStoryZoneId(luaindex journalQuestIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The story zone ID of the quest. |

## Example

```lua
local questIndex = 1
local zoneId = GetJournalQuestZoneStoryZoneId(questIndex)
