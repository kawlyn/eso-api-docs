+++
title = "GetJournalQuestRewardSkillLine"
api_version = "101051"
category = "General"
+++

# GetJournalQuestRewardSkillLine

Retrieves the skill type and index for a specific reward within a quest journal entry.

## Signature

```lua
GetJournalQuestRewardSkillLine(*luaindex* _journalQuestIndex_, *luaindex* _rewardIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |
| rewardIndex | luaindex | The index of the reward within the quest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of the skill line associated with the reward. |
| skillLineIndex | luaindex | The index of the skill line associated with the reward. |

## Example

```lua
local skillType = GetJournalQuestRewardSkillLine(journalQuestIndex, i)
