+++
title = "GetBattlegroundTeamSize"
api_version = "101051"
category = "General"
+++

# GetBattlegroundTeamSize

Returns the number of players on a specific team in a battleground.

## Signature

```lua
GetBattlegroundTeamSize(integer battlegroundId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundId | integer | The unique identifier of the battleground. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| teamSize | integer | The number of players on the specified team. |

## Example

```lua
local teamSize = GetBattlegroundTeamSize(12345)
