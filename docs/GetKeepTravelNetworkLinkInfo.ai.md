+++
title = "GetKeepTravelNetworkLinkInfo"
api_version = "101051"
category = "General"
+++

# GetKeepTravelNetworkLinkInfo

Returns information about a keep travel network link, including coordinates and ownership, for a specific link index and battleground context.

## Signature

```lua
GetKeepTravelNetworkLinkInfo(luaindex linkIndex, BattlegroundQueryContextType bgContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| linkIndex | luaindex | Index of the keep travel network link. |
| bgContext | BattlegroundQueryContextType | Context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| linkType | integer | Type of the travel link. |
| linkOwner | integer | Owner of the travel link. |
| restricedToAlliance | integer | Indicates if the link is restricted to an alliance. |
| startX | number | X coordinate of the link start. |
| startY | number | Y coordinate of the link start. |
| endX | number | X coordinate of the link end. |
| endY | number | Y coordinate of the link end. |

## Example

No examples found in call sites.
