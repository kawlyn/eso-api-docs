+++
title = "GetAddTitleRewardTitleInfo"
api_version = "101051"
category = "General"
+++

# GetAddTitleRewardTitleInfo

Retrieves the name and acquisition status of a title reward based on the provided reward ID.

## Signature

```lua
GetAddTitleRewardTitleInfo(*integer* _rewardId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the title reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| title | string | The name of the title. |
| isAcquired | bool | Whether the title has been acquired. |

## Example

```lua
local rewardTitleName, isAcquired = GetAddTitleRewardTitleInfo(rewardId)
