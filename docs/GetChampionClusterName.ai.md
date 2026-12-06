+++
title = "GetChampionClusterName"
api_version = "101051"
category = "General"
+++

# GetChampionClusterName

Returns the name of the champion cluster associated with a specific root champion skill ID.

## Signature

```lua
GetChampionClusterName(rootChampionSkillId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rootChampionSkillId | integer | The ID of the root champion skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| clusterName | string | The name of the champion cluster. |

## Example

```lua
local clusterName = GetChampionClusterName(12345)
