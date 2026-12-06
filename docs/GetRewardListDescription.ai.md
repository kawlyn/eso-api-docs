+++
title = "GetRewardListDescription"
api_version = "101051"
category = "General"
+++

# GetRewardListDescription

Returns the description string for a specific reward list based on the provided reward list ID.

## Signature

```lua
GetRewardListDescription(*integer* _rewardListId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardListId | integer | The ID of the reward list to retrieve the description for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The description string of the reward list. |

## Example

```lua
local rewardListId = 12345
local description = GetRewardListDescription(rewardListId)
