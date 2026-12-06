+++
title = "GetJournalQuestRewardInfo"
api_version = "101051"
category = "General"
+++

# GetJournalQuestRewardInfo

Retrieves information about a specific reward for a quest in the journal.

## Signature

```lua
GetJournalQuestRewardInfo(*luaindex* _journalQuestIndex_, *luaindex* _rewardIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | Index of the quest in the journal. |
| rewardIndex | luaindex | Index of the specific reward to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| type | [RewardType|#RewardType] | The type of the reward. |
| name | string | The name of the reward. |
| amount | integer | The amount of the reward. |
| iconFile | textureName | The icon file for the reward. |
| meetsUsageRequirement | bool | Whether the player meets the usage requirement for the reward. |
| itemDisplayQuality | [ItemDisplayQuality|#ItemDisplayQuality] | The display quality of the reward. |
| itemType | [RewardItemType|#RewardItemType]:nilable | The type of the reward item. |

## Example

```lua
local numRewards = GetJournalQuestNumRewards(journalQuestIndex)
for i = 1, numRewards do
    local rewardType, name, amount, icon, meetsUsageRequirement, itemDisplayQuality, itemType = GetJournalQuestRewardInfo(journalQuestIndex, i)
end
