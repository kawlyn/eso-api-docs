+++
title = "RemoveScriptedEventInviteForQuest"
api_version = "101051"
category = "General"
+++

# RemoveScriptedEventInviteForQuest

Removes the scripted event invite for the specified quest.

## Signature

```lua
RemoveScriptedEventInviteForQuest(*string* _questName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| questName | string | The name of the quest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local questName = "MyQuestName"
RemoveScriptedEventInviteForQuest(questName)
