+++
title = "GetNumPatronsFavoringPlayerPerspective"
api_version = "101051"
category = "General"
+++

# GetNumPatronsFavoringPlayerPerspective

Returns the number of patrons favoring a specific player perspective in the Tribute game mode.

## Signature

```lua
GetNumPatronsFavoringPlayerPerspective(playerPerspective)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| playerPerspective | TributePlayerPerspective | The perspective to check, such as Self or Opponent. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numPatronsFavored | integer | The number of patrons favoring the specified perspective. |

## Example

```lua
local opponentFavorCount = GetNumPatronsFavoringPlayerPerspective(TRIBUTE_PLAYER_PERSPECTIVE_OPPONENT)
local localPlayerFavorCount = GetNumPatronsFavoringPlayerPerspective(TRIBUTE_PLAYER_PERSPECTIVE_SELF)
