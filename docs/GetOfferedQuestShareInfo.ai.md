+++
title = "GetOfferedQuestShareInfo"
api_version = "101051"
category = "General"
+++

# GetOfferedQuestShareInfo

Retrieves information about a quest share offer, including the quest name, character name, request time, and display name.

## Signature

```lua
GetOfferedQuestShareInfo(*integer* _questId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| questId | integer | The ID of the quest to get information for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| questName | string | The name of the quest. |
| characterName | string | The name of the character offering the quest. |
| millisecondsSinceRequest | integer | The time elapsed since the request was made. |
| displayName | string | The display name of the player offering the quest. |

## Example

```lua
local questName, characterName, millisecondsSinceRequest, displayName = GetOfferedQuestShareInfo(questId)
