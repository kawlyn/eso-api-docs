+++
title = "IsAssignedBattlegroundContext"
api_version = "101051"
category = "General"
+++

# IsAssignedBattlegroundContext

Checks if the provided battleground context matches the currently assigned campaign context.

## Signature

```lua
IsAssignedBattlegroundContext(*integer* _battlegroundContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundContext | integer | The battleground context to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isAssigned | bool | True if the context is the assigned campaign, false otherwise. |

## Example

```lua
local function IsMapShowingBattlegroundContext(bgContext)
    local _, queryType = ZO_WorldMap_GetCampaign()
    return (queryType == BGQUERY_ASSIGNED_CAMPAIGN and IsAssignedBattlegroundContext(bgContext))
end
