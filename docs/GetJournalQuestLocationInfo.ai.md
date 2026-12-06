+++
title = "GetJournalQuestLocationInfo"
api_version = "101051"
category = "General"
+++

# GetJournalQuestLocationInfo

Returns the zone name, objective name, and indices for a specific quest index.

## Signature

```lua
GetJournalQuestLocationInfo(*luaindex* _journalQuestIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneName | string | The name of the zone. |
| objectiveName | string | The name of the objective. |
| zoneIndex | luaindex | The index of the zone. |
| poiIndex | luaindex | The index of the point of interest. |

## Example

```lua
local zone = GetJournalQuestLocationInfo(i)
