+++
title = "GetCompletedQuestLocationInfo"
api_version = "101051"
category = "General"
+++

# GetCompletedQuestLocationInfo

Returns the zone name, objective name, zone index, and point of interest index for a completed quest.

## Signature

```lua
GetCompletedQuestLocationInfo(*integer* _questId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| questId | integer | The ID of the completed quest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneName | string | The name of the zone. |
| objectiveName | string | The name of the objective. |
| zoneIndex | luaindex | The index of the zone. |
| poiIndex | luaindex | The index of the point of interest. |

## Example

```lua
local zoneName, objectiveName, zoneIndex, poiIndex = GetCompletedQuestLocationInfo(questId)
