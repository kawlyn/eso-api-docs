+++
title = "GetKeepDefensiveLevel"
api_version = "101051"
category = "General"
+++

# GetKeepDefensiveLevel

Returns the defensive level of a keep, optionally limited to the highest upgrade level.

## Signature

```lua
GetKeepDefensiveLevel(integer keepId, BattlegroundQueryContextType battlegroundContext, bool limitToHighestUpgradeLevel)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| battlegroundContext | BattlegroundQueryContextType | The context type for the battleground query. |
| limitToHighestUpgradeLevel | bool | Whether to limit the result to the highest upgrade level. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| defensiveLevel | integer | The defensive level of the keep. |

## Example

```lua
local keepId = 123
local level = GetKeepDefensiveLevel(keepId, BATTLEGROUND_QUERY_CONTEXT_ALL, true)
