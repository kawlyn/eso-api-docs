+++
title = "GetKeepUpgradeDetails"
api_version = "101051"
category = "General"
+++

# GetKeepUpgradeDetails

Retrieves details for a specific keep upgrade at a given level and resource type.

## Signature

```lua
GetKeepUpgradeDetails(integer keepId, BattlegroundQueryContextType battlegroundContext, KeepResourceType resourceType, integer level, luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| battlegroundContext | BattlegroundQueryContextType | The context type for the battleground query. |
| resourceType | KeepResourceType | The type of resource for the keep. |
| level | integer | The level of the keep. |
| index | luaindex | The index of the upgrade. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| upgradeName | string | The name of the upgrade. |
| upgradeDetails | string | Details about the upgrade. |
| upgradeIcon | textureName | The icon path for the upgrade. |
| active | bool | Whether the upgrade is currently active. |

## Example

```lua
local upgradeName, upgradeDetails, upgradeIcon, active = GetKeepUpgradeDetails(keepId, battlegroundContext, resourceType, level, index)
