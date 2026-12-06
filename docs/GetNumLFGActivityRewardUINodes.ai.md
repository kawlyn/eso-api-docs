+++
title = "GetNumLFGActivityRewardUINodes"
api_version = "101051"
category = "General"
+++

# GetNumLFGActivityRewardUINodes

Returns the number of reward nodes associated with a specific LFG activity reward UI data ID.

## Signature

```lua
GetNumLFGActivityRewardUINodes(*integer* _rewardUIDataId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardUIDataId | integer | The ID of the LFG activity reward UI data. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numNodes | integer | The number of reward nodes. |

## Example

```lua
local numNodes = GetNumLFGActivityRewardUINodes(lfgRewardUIDataId)
