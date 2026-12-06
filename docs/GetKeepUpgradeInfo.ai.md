+++
title = "GetKeepUpgradeInfo"
api_version = "101051"
category = "General"
+++

# GetKeepUpgradeInfo

Retrieves the current resource amount, the amount required for the next level, and the upkeep cost per minute for a specific keep upgrade level.

## Signature

```lua
GetKeepUpgradeInfo(*integer* _keepId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_, *[KeepUpgradePath|#KeepUpgradePath]* _upgradePath_, *integer* _level_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the battleground query. |
| upgradePath | [KeepUpgradePath|#KeepUpgradePath] | The path of the keep upgrade. |
| level | integer | The level of the upgrade. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentAmount | integer | The current amount of resources. |
| amountForNextLevel | integer | The amount of resources required for the next level. |
| upkeepPerMinute | integer | The upkeep cost per minute. |

## Example

```lua
local currentAmount, amountForNextLevel, upkeepPerMinute = GetKeepUpgradeInfo(keepId, BATTLEGROUNDS_QUERY_CONTEXT_TYPE_DEFAULT, KEEP_UPGRADE_PATH_RESOURCE, 1)
