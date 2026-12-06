+++
title = "GetKeepHighestUpgradeLevel"
api_version = "101051"
category = "General"
+++

# GetKeepHighestUpgradeLevel

Returns the highest upgrade level for a specific keep, context, and upgrade line.

## Signature

```lua
GetKeepHighestUpgradeLevel(integer keepId, BattlegroundQueryContextType battlegroundContext, KeepUpgradeLine upgradeLine)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| battlegroundContext | BattlegroundQueryContextType | The context type for the battleground query. |
| upgradeLine | KeepUpgradeLine | The specific upgrade line to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| highestUpgradeLevel | integer | The highest upgrade level achieved. |

## Example

```lua
local highestLevel = GetKeepHighestUpgradeLevel(keepId, BATTLEGROUND_QUERY_CONTEXT_ALL, KEEP_UPGRADE_LINE_WALL)
