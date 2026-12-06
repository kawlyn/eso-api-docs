+++
title = "GetJournalQuestZoneDisplayType"
api_version = "101051"
category = "General"
+++

# GetJournalQuestZoneDisplayType

Returns the display type of the quest zone based on the provided journal quest index.

## Signature

```lua
GetJournalQuestZoneDisplayType(*luaindex* _journalQuestIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneDisplayType | [ZoneDisplayType|#ZoneDisplayType] | The display type of the quest zone. |

## Example

```lua
local zoneDisplayType = GetJournalQuestZoneDisplayType(journalIndex)
