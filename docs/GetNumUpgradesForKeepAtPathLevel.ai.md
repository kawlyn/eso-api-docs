+++
title = "GetNumUpgradesForKeepAtPathLevel"
api_version = "101051"
category = "General"
+++

# GetNumUpgradesForKeepAtPathLevel

Returns the number of upgrades available for a specific keep at a given level.

## Signature

```lua
GetNumUpgradesForKeepAtPathLevel(integer keepId, BattlegroundQueryContextType battlegroundContext, KeepUpgradePath upgradePath, integer level)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| battlegroundContext | BattlegroundQueryContextType | The context type for the battleground query. |
| upgradePath | KeepUpgradePath | The type of upgrade path. |
| level | integer | The level of the keep. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numUpgrades | integer | The number of available upgrades. |

## Example

```lua
return GetNumUpgradesForKeepAtPathLevel(self.keepId, self.bgQueryType, self.upgradePath, level)
