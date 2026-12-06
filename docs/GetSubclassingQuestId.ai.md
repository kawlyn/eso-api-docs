+++
title = "GetSubclassingQuestId"
api_version = "101051"
category = "General"
+++

# GetSubclassingQuestId

Returns the quest ID associated with unlocking subclassing.

## Signature

```lua
GetSubclassingQuestId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| questId | integer | The quest ID associated with unlocking subclassing. |

## Example

```lua
local questId = GetSubclassingQuestId()
local questNameText = zo_strformat(SI_SKILLS_SUBCLASSING_UNLOCK_QUEST_TEXT, GetQuestName(questId))
