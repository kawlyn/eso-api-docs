+++
title = "HasClaimedAccountReward"
api_version = "101051"
category = "General"
+++

# HasClaimedAccountReward

Checks whether a specific account reward has been claimed by the player.

## Signature

```lua
HasClaimedAccountReward(*integer* _rewardDefId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardDefId | integer | The definition ID of the account reward to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasClaimedAccountReward | bool | `true` if the reward has been claimed, otherwise `false`. |

## Example

```lua
local rewardId = 12345
if HasClaimedAccountReward(rewardId) then
    print("Reward has been claimed")
end
