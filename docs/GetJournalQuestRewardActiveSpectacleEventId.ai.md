+++
title = "GetJournalQuestRewardActiveSpectacleEventId"
api_version = "101051"
category = "General"
+++

# GetJournalQuestRewardActiveSpectacleEventId

Returns the ID of the active spectacle event for a specific journal quest reward.

## Signature

```lua
GetJournalQuestRewardActiveSpectacleEventId(*luaindex* _journalQuestIndex_, *luaindex* _rewardIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the journal quest. |
| rewardIndex | luaindex | The index of the reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| activeSpectacleEventId | integer | The ID of the active spectacle event. |

## Example

```lua
local spectacleId = GetJournalQuestRewardActiveSpectacleEventId(journalQuestIndex, i)
