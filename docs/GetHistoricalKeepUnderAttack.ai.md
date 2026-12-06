+++
title = "GetHistoricalKeepUnderAttack"
api_version = "101051"
category = "General"
+++

# GetHistoricalKeepUnderAttack

Returns whether a keep was under attack at a specific historical point in time.

## Signature

```lua
GetHistoricalKeepUnderAttack(integer keepId, BattlegroundQueryContextType battlegroundContext, number historyPercent)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep to check. |
| battlegroundContext | BattlegroundQueryContextType | The context type for the battleground query. |
| historyPercent | number | The percentage of history to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| underAttack | bool | True if the keep was under attack, false otherwise. |

## Example

```lua
local historyPercent = 0.5
local battlegroundContext = BATTLEGROUND_QUERY_CONTEXT_ALL
local keepUnderAttack = GetHistoricalKeepUnderAttack(12345, battlegroundContext, historyPercent)
if keepUnderAttack then
    print("Keep was under attack")
end
