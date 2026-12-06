+++
title = "GetTributeGeneralMatchRewardListId"
api_version = "101051"
category = "General"
+++

# GetTributeGeneralMatchRewardListId

Returns the ID of the general match reward list for the Tribute system.

## Signature

```lua
GetTributeGeneralMatchRewardListId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardListId | integer | The ID of the general match reward list. |

## Example

```lua
local standardRewardListId = GetTributeGeneralMatchRewardListId()
local matchStandardRewards = REWARDS_MANAGER:GetAllRewardInfoForRewardList(standardRewardListId)
