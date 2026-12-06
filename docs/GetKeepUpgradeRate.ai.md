+++
title = "GetKeepUpgradeRate"
api_version = "101051"
category = "General"
+++

# GetKeepUpgradeRate

Returns the upgrade rate for a specific keep, context, and upgrade line.

## Signature

```lua
GetKeepUpgradeRate(*integer* _keepId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_, *[KeepUpgradeLine|#KeepUpgradeLine]* _upgradeLine_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the battleground query. |
| upgradeLine | [KeepUpgradeLine|#KeepUpgradeLine] | The specific upgrade line to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rate | integer | The upgrade rate for the specified keep, context, and upgrade line. |

## Example

```lua
local rate = GetKeepUpgradeRate(keepId, battlegroundContext, upgradeLine)
