+++
title = "GetCampaignHistoryWindow"
api_version = "101051"
category = "General"
+++

# GetCampaignHistoryWindow

Returns the start and end time ranges in seconds ago for the campaign history window based on the specified battleground query context.

## Signature

```lua
GetCampaignHistoryWindow([BattlegroundQueryContextType|#BattlegroundQueryContextType] battlegroundContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundContext | BattlegroundQueryContextType | The type of battleground query context to get the history window for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| windowStartSecsAgo | integer | The start time of the history window in seconds ago. |
| windowEndSecsAgo | integer | The end time of the history window in seconds ago. |

## Example

No examples found in call sites.
