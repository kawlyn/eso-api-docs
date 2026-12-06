+++
title = "GetTributeClubRankRewardListIdByIndex"
api_version = "101051"
category = "General"
+++

# GetTributeClubRankRewardListIdByIndex

Retrieves the ID of a specific tribute club rank reward list based on its index.

## Signature

```lua
GetTributeClubRankRewardListIdByIndex(*luaindex* _rewardListIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardListIndex | luaindex | The index of the reward list to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardListId | integer | The ID of the reward list at the specified index. |

## Example

```lua
local clubRankRewardListId = GetTributeClubRankRewardListIdByIndex(clubRankRewardListIndex)
