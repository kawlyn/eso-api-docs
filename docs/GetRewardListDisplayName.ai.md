+++
title = "GetRewardListDisplayName"
api_version = "101051"
category = "General"
+++

# GetRewardListDisplayName

Returns the display name of a reward list based on the provided reward list ID.

## Signature

```lua
GetRewardListDisplayName(*integer* _rewardListId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardListId | integer | The ID of the reward list. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the reward list. |

## Example

```lua
local rewardListId = 1
local displayName = GetRewardListDisplayName(rewardListId)
print(displayName)
