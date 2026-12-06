+++
title = "ResetCampaignHistoryWindow"
api_version = "101051"
category = "General"
+++

# ResetCampaignHistoryWindow

Resets the campaign history window for the specified battleground context.

## Signature

```lua
ResetCampaignHistoryWindow([BattlegroundQueryContextType|#BattlegroundQueryContextType] battlegroundContext, number currentHistoryPercent)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the battleground query. |
| currentHistoryPercent | number | The current history percentage. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requiresRebuild | bool | True if a rebuild is required, otherwise false. |

## Example

```lua
ResetCampaignHistoryWindow(ZO_WorldMap_GetBattlegroundQueryType())
