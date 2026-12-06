+++
title = "GetSecondsUntilKeepClaimAvailable"
api_version = "101051"
category = "General"
+++

# GetSecondsUntilKeepClaimAvailable

Returns the number of seconds remaining until a keep can be claimed based on the provided keep ID and context.

## Signature

```lua
GetSecondsUntilKeepClaimAvailable(*integer* _keepId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep to check. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| secondsUntilAvailable | integer | The number of seconds remaining until the keep can be claimed. |

## Example

```lua
local time = GetSecondsUntilKeepClaimAvailable(keepId, BGQUERY_LOCAL)
