+++
title = "GetKeepResourceInfo"
api_version = "101051"
category = "General"
+++

# GetKeepResourceInfo

Retrieves the current amount, the amount required for the next level, and the upkeep per minute for a specific keep resource level.

## Signature

```lua
GetKeepResourceInfo(*integer* _keepId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_, *[KeepResourceType|#KeepResourceType]* _resourceType_, *integer* _level_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for battleground queries. |
| resourceType | [KeepResourceType|#KeepResourceType] | The type of resource for the keep. |
| level | integer | The level of the keep resource to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentAmount | integer | The current amount of the resource. |
| amountForNextLevel | integer | The amount required to reach the next level. |
| upkeepPerMinute | integer | The upkeep cost per minute. |

## Example

```lua
local currentAmount, amountForNextLevel, upkeepPerMinute = GetKeepResourceInfo(keepId, BATTLEGROUNDS_QUERY_CONTEXT_ALL, KEEP_RESOURCE_TYPE_GOLD, 1)
