+++
title = "GetHousingStarterQuestId"
api_version = "101051"
category = "General"
+++

# GetHousingStarterQuestId

Returns the quest ID for the starter quest related to housing.

## Signature

```lua
GetHousingStarterQuestId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| questId | integer | The quest ID for the housing starter quest. |

## Example

```lua
local questId = GetHousingStarterQuestId()
local questName = GetQuestName(questId)
