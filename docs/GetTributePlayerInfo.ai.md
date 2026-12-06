+++
title = "GetTributePlayerInfo"
api_version = "101051"
category = "General"
+++

# GetTributePlayerInfo

Returns the name and player type for a specified perspective in a Tribute match.

## Signature

```lua
GetTributePlayerInfo([TributePlayerPerspective|#TributePlayerPerspective] playerPerspective)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| playerPerspective | [TributePlayerPerspective|#TributePlayerPerspective] | The perspective to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the player. |
| playerType | [TributePlayerType|#TributePlayerType] | The type of the player. |

## Example

```lua
local playerName, playerType = GetTributePlayerInfo(TRIBUTE_PLAYER_PERSPECTIVE_SELF)
playerName = ZO_FormatUserFacingDisplayName(playerName)
local opponentName, opponentPlayerType = GetTributePlayerInfo(TRIBUTE_PLAYER_PERSPECTIVE_OPPONENT)
opponentName = playerType ~= TRIBUTE_PLAYER_TYPE_NPC and ZO_FormatUserFacingDisplayName(opponentName) or opponentName
