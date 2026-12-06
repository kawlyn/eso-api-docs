+++
title = "GetQuestZoneId"
api_version = "101051"
category = "General"
+++

# GetQuestZoneId

Returns the ID of the zone associated with the specified quest.

## Signature

```lua
GetQuestZoneId(questId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| questId | integer | The ID of the quest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone associated with the quest. |

## Example

```lua
local introQuestId = GetCompanionIntroQuestId(companionId)
local zoneId = GetQuestZoneId(introQuestId)
