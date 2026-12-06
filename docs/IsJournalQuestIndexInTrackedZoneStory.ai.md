+++
title = "IsJournalQuestIndexInTrackedZoneStory"
api_version = "101051"
category = "General"
+++

# IsJournalQuestIndexInTrackedZoneStory

Checks if a specific journal quest index is part of the currently tracked zone story.

## Signature

```lua
IsJournalQuestIndexInTrackedZoneStory(*luaindex* _journalQuestIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the journal quest to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInTrackedZoneStory | bool | True if the quest is part of the tracked zone story, false otherwise. |

## Example

```lua
if IsZoneStoryAssisted() and IsJournalQuestIndexInTrackedZoneStory(questIndex) then
    ClearTrackedZoneStory()
end
