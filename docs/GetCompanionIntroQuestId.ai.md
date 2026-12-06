+++
title = "GetCompanionIntroQuestId"
api_version = "101051"
category = "General"
+++

# GetCompanionIntroQuestId

Returns the quest ID associated with the introduction of the specified companion.

## Signature

```lua
GetCompanionIntroQuestId(*integer* _companionId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| companionId | integer | The ID of the companion. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| questId | integer | The quest ID for the companion's introduction. |

## Example

```lua
local companionId = GetCollectibleReferenceId(collectibleId)
local introQuestId = GetCompanionIntroQuestId(companionId)
local zoneId = GetQuestZoneId(introQuestId)
