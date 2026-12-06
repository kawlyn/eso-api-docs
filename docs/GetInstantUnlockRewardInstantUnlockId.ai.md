+++
title = "GetInstantUnlockRewardInstantUnlockId"
api_version = "101051"
category = "General"
+++

# GetInstantUnlockRewardInstantUnlockId

Retrieves the ID of the instant unlock associated with a specific reward entry.

## Signature

```lua
GetInstantUnlockRewardInstantUnlockId(*integer* _rewardId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| instantUnlockId | integer | The ID of the instant unlock associated with the reward. |

## Example

```lua
local instantUnlockId = GetInstantUnlockRewardInstantUnlockId(rewardId)
self:LayoutInstantUnlock(instantUnlockId)
