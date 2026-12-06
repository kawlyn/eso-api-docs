+++
title = "GetJournalQuestRewardTributeCardUpgradeInfo"
api_version = "101051"
category = "General"
+++

# GetJournalQuestRewardTributeCardUpgradeInfo

Returns the patron definition ID and card index for a tribute card upgrade reward associated with a journal quest.

## Signature

```lua
GetJournalQuestRewardTributeCardUpgradeInfo(luaindex journalQuestIndex, luaindex rewardIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the journal quest. |
| rewardIndex | luaindex | The index of the reward item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| patronDefId | integer | The definition ID of the patron. |
| cardIndex | luaindex | The index of the card. |

## Example

```lua
local patronDefId, cardIndex = GetJournalQuestRewardTributeCardUpgradeInfo(journalQuestIndex, i)
