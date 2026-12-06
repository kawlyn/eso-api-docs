+++
title = "GetHistoricalKeepTravelNetworkLinkInfo"
api_version = "101051"
category = "General"
+++

# GetHistoricalKeepTravelNetworkLinkInfo

Retrieves information about historical keep travel network links for a specific context and history percentage.

## Signature

```lua
GetHistoricalKeepTravelNetworkLinkInfo(luaindex linkIndex, [BattlegroundQueryContextType|#BattlegroundQueryContextType] bgContext, number historyPercent)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| linkIndex | luaindex | The index of the link to retrieve. |
| bgContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for battleground queries. |
| historyPercent | number | The percentage of history to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| linkType | integer | The type of the link. |
| linkOwner | integer | The owner of the link. |
| restricedToAlliance | integer | Indicates if the link is restricted to an alliance. |
| startX | number | The normalized X coordinate of the start point. |
| startY | number | The normalized Y coordinate of the start point. |
| endX | number | The normalized X coordinate of the end point. |
| endY | number | The normalized Y coordinate of the end point. |

## Example

```lua
local linkType, linkOwner, restrictedToAlliance, startX, startY, endX, endY = GetHistoricalKeepTravelNetworkLinkInfo(linkIndex, bgContext, historyPercent)
