+++
title = "AddMapQuestPins"
api_version = "101051"
category = "General"
+++

# AddMapQuestPins

Adds a quest pin to the map interface for the specified journal quest index and tracking level.

## Signature

```lua
AddMapQuestPins(luaindex journalQuestIndex, [TrackingLevel|#TrackingLevel] trackingLevel)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |
| trackingLevel | [TrackingLevel|#TrackingLevel] | The tracking level of the quest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local trackingLevel = GetTrackingLevel(TRACK_TYPE_QUEST, journalIndex)
AddMapQuestPins(journalIndex, trackingLevel)
