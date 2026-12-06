+++
title = "GetNumUpgradesForKeepAtResourceLevel"
api_version = "101051"
category = "General"
+++

# GetNumUpgradesForKeepAtResourceLevel

Returns the number of upgrades available for a specific keep resource at a given level.

## Signature

```lua
GetNumUpgradesForKeepAtResourceLevel(*integer* _keepId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_, *[KeepResourceType|#KeepResourceType]* _resourceType_, *integer* _level_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for battleground queries. |
| resourceType | [KeepResourceType|#KeepResourceType] | The type of keep resource. |
| level | integer | The level of the keep resource. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numUpgrades | integer | The number of upgrades available for the keep resource at the specified level. |

## Example

```lua
local numUpgrades = GetNumUpgradesForKeepAtResourceLevel(keepId, BATTLEGROUND_QUERY_CONTEXT_DEFAULT, KEEP_RESOURCE_WALL, level)
