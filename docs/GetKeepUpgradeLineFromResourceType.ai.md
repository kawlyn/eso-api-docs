+++
title = "GetKeepUpgradeLineFromResourceType"
api_version = "101051"
category = "General"
+++

# GetKeepUpgradeLineFromResourceType

Returns the keep upgrade line associated with the specified keep resource type.

## Signature

```lua
GetKeepUpgradeLineFromResourceType(*[KeepResourceType|#KeepResourceType]* _resourceType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| resourceType | KeepResourceType | The keep resource type to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| upgradeLine | KeepUpgradeLine | The upgrade line corresponding to the resource type. |

## Example

```lua
local upgradeLine = GetKeepUpgradeLineFromResourceType(KEEP_RESOURCE_TYPE_CYRODIIL)
