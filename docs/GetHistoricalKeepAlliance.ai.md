+++
title = "GetHistoricalKeepAlliance"
api_version = "101051"
category = "General"
+++

# GetHistoricalKeepAlliance

Returns the alliance associated with a keep at a specific historical percentage.

## Signature

```lua
GetHistoricalKeepAlliance(integer keepId, [BattlegroundQueryContextType|#BattlegroundQueryContextType] battlegroundContext, number historyPercent)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for battleground queries. |
| historyPercent | number | The historical percentage to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| alliance | integer | The alliance associated with the keep at the specified historical percentage. |

## Example

```lua
local alliance = GetHistoricalKeepAlliance(keepId, battlegroundContext, historyPercent)
