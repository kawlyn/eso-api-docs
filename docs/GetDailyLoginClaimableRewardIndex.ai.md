+++
title = "GetDailyLoginClaimableRewardIndex"
api_version = "101051"
category = "General"
+++

# GetDailyLoginClaimableRewardIndex

Returns the index of the daily login reward that is currently available to be claimed.

## Signature

```lua
GetDailyLoginClaimableRewardIndex()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardIndex | luaindex:nilable | The index of the daily login reward that can be claimed, or nil if no reward is available. |

## Example

```lua
local claimableRewardIndex = GetDailyLoginClaimableRewardIndex()
if claimableRewardIndex then
    -- Logic to claim the reward
end
