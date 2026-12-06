+++
title = "GetJournalQuestRewardCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetJournalQuestRewardCollectibleId

Returns the collectible definition ID for a specific reward of a journal quest.

## Signature

```lua
GetJournalQuestRewardCollectibleId(*luaindex* _journalQuestIndex_, *luaindex* _rewardIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the journal quest. |
| rewardIndex | luaindex | The index of the reward within the quest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardCollectibleDefId | integer | The collectible definition ID for the specified reward. |

## Example

```lua
local collectibleId = GetJournalQuestRewardCollectibleId(journalQuestIndex, i)
