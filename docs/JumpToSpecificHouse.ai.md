+++
title = "JumpToSpecificHouse"
api_version = "101051"
category = "Group & Instance"
+++

# JumpToSpecificHouse

Teleports the player to a specific house based on the provided display name, house ID, and tour flag.

## Signature

```lua
JumpToSpecificHouse(string displayName, integer houseId, bool fromHouseTours)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the player who owns the house. |
| houseId | integer | The unique identifier of the house. |
| fromHouseTours | bool | A boolean flag indicating if the jump is initiated from house tours. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local accountName = "PlayerName"
local houseId = 12345
local fromHouseTours = false

JumpToSpecificHouse(accountName, houseId, fromHouseTours)
SCENE_MANAGER:ShowBaseScene()
