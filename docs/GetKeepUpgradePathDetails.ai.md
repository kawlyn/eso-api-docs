+++
title = "GetKeepUpgradePathDetails"
api_version = "101051"
category = "General"
+++

# GetKeepUpgradePathDetails

Returns details about a specific upgrade path level for a keep, including the upgrade name, details, icon, and active status.

## Signature

```lua
GetKeepUpgradePathDetails(*integer* _keepId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_, *[KeepUpgradePath|#KeepUpgradePath]* _upgradePath_, *integer* _level_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the battleground query. |
| upgradePath | [KeepUpgradePath|#KeepUpgradePath] | The type of upgrade path. |
| level | integer | The level of the upgrade. |
| index | luaindex | The index of the upgrade. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| upgradeName | string | The name of the upgrade. |
| upgradeDetails | string | The details of the upgrade. |
| icon | textureName | The icon texture for the upgrade. |
| active | bool | Whether the upgrade is active. |

## Example

```lua
local upgradeName, upgradeDetails, icon, active = GetKeepUpgradePathDetails(keepId, battlegroundContext, upgradePath, level, index)
