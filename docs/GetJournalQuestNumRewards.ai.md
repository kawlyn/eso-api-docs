+++
title = "GetJournalQuestNumRewards"
api_version = "101051"
category = "General"
+++

# GetJournalQuestNumRewards

Returns the number of rewards associated with the specified journal quest.

## Signature

```lua
GetJournalQuestNumRewards(*luaindex* _journalQuestIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the journal quest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer | The number of rewards for the specified journal quest. |

## Example

```lua
local numRewards = GetJournalQuestNumRewards(journalQuestIndex)
