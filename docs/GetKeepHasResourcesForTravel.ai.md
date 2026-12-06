+++
title = "GetKeepHasResourcesForTravel"
api_version = "101051"
category = "General"
+++

# GetKeepHasResourcesForTravel

Checks if a specific keep has resources available for travel.

## Signature

```lua
GetKeepHasResourcesForTravel(integer keepId, BattlegroundQueryContextType bgContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep to check. |
| bgContext | BattlegroundQueryContextType | The context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasResources | bool | True if the keep has resources for travel, false otherwise. |

## Example

```lua
local hasResources = GetKeepHasResourcesForTravel(keepId, bgContext)
