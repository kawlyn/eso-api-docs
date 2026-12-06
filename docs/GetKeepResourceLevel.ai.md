+++
title = "GetKeepResourceLevel"
api_version = "101051"
category = "General"
+++

# GetKeepResourceLevel

Returns the level of a keep resource based on the specified parameters.

## Signature

```lua
GetKeepResourceLevel(integer keepId, BattlegroundQueryContextType battlegroundContext, KeepResourceType resourceType, bool limitToHighestUpgradeLevel)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| battlegroundContext | BattlegroundQueryContextType | The context type for the battleground query. |
| resourceType | KeepResourceType | The type of keep resource. |
| limitToHighestUpgradeLevel | bool | Whether to limit the result to the highest upgrade level. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| resourceLevel | integer | The current level of the keep resource. |

## Example

```lua
local keepId = 123
local bgContext = BATTLEGROUNDS_QUERY_CONTEXT_TYPE_DEFAULT
local resourceType = KEEP_RESOURCE_TYPE_MAGICKA
local level = GetKeepResourceLevel(keepId, bgContext, resourceType, true)
