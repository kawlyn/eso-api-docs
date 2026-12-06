+++
title = "GetNumTributeClubRankRewardLists"
api_version = "101051"
category = "General"
+++

# GetNumTributeClubRankRewardLists

Returns the total number of Tribute Club rank reward lists.

## Signature

```lua
GetNumTributeClubRankRewardLists()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numTributeClubRankRewardLists | integer | The number of Tribute Club rank reward lists. |

## Example

```lua
local numClubRankRewardLists = GetNumTributeClubRankRewardLists()
if numClubRankRewardLists > 0 then
    for clubRankRewardListIndex = 1, numClubRankRewardLists do
        local clubRankRewardListId = GetTributeClubRankRewardListIdByIndex(clubRankRewardListIndex)
        local clubRankRewardList = REWARDS_MANAGER:GetAllRewardInfoForRewardList(clubRankRewardListId)
    end
end
