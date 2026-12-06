+++
title = "GetKeepAlliance"
api_version = "101051"
category = "General"
+++

# GetKeepAlliance

Returns the alliance controlling the keep with the specified ID.

## Signature

```lua
GetKeepAlliance(*integer* _keepId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep to query. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| alliance | integer | The alliance controlling the keep. |

## Example

```lua
local keepAlliance = GetKeepAlliance(keepId, self.queryType)
if keepAlliance ~= ALLIANCE_NONE then
    keep.iconControl:SetColor(GetInterfaceColor(INTERFACE_COLOR_TYPE_ALLIANCE, keepAlliance))
end
