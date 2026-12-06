+++
title = "GetKeepUpgradeLineFromUpgradePath"
api_version = "101051"
category = "General"
+++

# GetKeepUpgradeLineFromUpgradePath

Retrieves the keep upgrade line associated with a specific keep upgrade path.

## Signature

```lua
GetKeepUpgradeLineFromUpgradePath(upgradePath)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| upgradePath | KeepUpgradePath | The keep upgrade path to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| upgradeLine | KeepUpgradeLine | The keep upgrade line corresponding to the path. |

## Example

```lua
local upgradeLine = GetKeepUpgradeLineFromUpgradePath(keepPath)
