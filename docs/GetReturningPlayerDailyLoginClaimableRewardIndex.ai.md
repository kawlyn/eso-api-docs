+++
title = "GetReturningPlayerDailyLoginClaimableRewardIndex"
api_version = "101051"
category = "General"
+++

# GetReturningPlayerDailyLoginClaimableRewardIndex

Returns the index of the daily login reward that can be claimed, or nil if none are available.

## Signature

```lua
GetReturningPlayerDailyLoginClaimableRewardIndex()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardIndex | luaindex:nilable | The index of the daily login reward that can be claimed, or nil if none are available. |

## Example

```lua
local claimableRewardIndex = GetReturningPlayerDailyLoginClaimableRewardIndex()
if claimableRewardIndex ~= nil then
    -- Logic to claim or display the reward
end
