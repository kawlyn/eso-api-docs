+++
title = "GetNumRewardListEntries"
api_version = "101051"
category = "General"
+++

# GetNumRewardListEntries

Returns the number of entries in the reward list with the given ID.

## Signature

```lua
GetNumRewardListEntries(*integer* _rewardListId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardListId | integer | The ID of the reward list to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRewards | integer | The number of entries in the specified reward list. |

## Example

```lua
local numRewards = GetNumRewardListEntries(rewardListId)
