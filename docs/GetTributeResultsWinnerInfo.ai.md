+++
title = "GetTributeResultsWinnerInfo"
api_version = "101051"
category = "General"
+++

# GetTributeResultsWinnerInfo

Returns information about the winner of a tribute match, including the winning player's perspective and the type of victory.

## Signature

```lua
GetTributeResultsWinnerInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| winningPlayerPerspective | TributePlayerPerspective | The perspective of the winning player. |
| victoryType | TributeVictoryType | The type of victory achieved. |

## Example

```lua
local victor, victoryType = GetTributeResultsWinnerInfo()
if victor == TRIBUTE_PLAYER_PERSPECTIVE_SELF then
    print("You won the match.")
end
