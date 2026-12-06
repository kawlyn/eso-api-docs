+++
title = "SetMapQuestPinsTrackingLevel"
api_version = "101051"
category = "General"
+++

# SetMapQuestPinsTrackingLevel

Sets the tracking level for a quest pin displayed on the world map.

## Signature

```lua
SetMapQuestPinsTrackingLevel(*luaindex* journalQuestIndex, *[TrackingLevel|#TrackingLevel]* trackingLevel)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |
| trackingLevel | [TrackingLevel|#TrackingLevel] | The tracking level to set for the quest pin. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetMapQuestPinsTrackingLevel(questIndex, TRACKING_LEVEL_UNTRACKED)
