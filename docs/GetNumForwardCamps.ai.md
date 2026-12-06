+++
title = "GetNumForwardCamps"
api_version = "101051"
category = "General"
+++

# GetNumForwardCamps

Returns the number of forward camps for the specified battleground context.

## Signature

```lua
GetNumForwardCamps(*[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundContext | BattlegroundQueryContextType | The context type to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| num | integer | The number of forward camps. |

## Example

```lua
local context = BATTLEGROUND_QUERY_CONTEXT_ALL
for i = 1, GetNumForwardCamps(context) do
    local pinType, normalizedX, normalizedY, normalizedRadius, useable = GetForwardCampPinInfo(context, i)
end
