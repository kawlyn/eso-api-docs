+++
title = "GetRewardPreviewActionDisplayName"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetRewardPreviewActionDisplayName

Returns the display name of a specific action for a reward preview item.

## Signature

```lua
GetRewardPreviewActionDisplayName(*integer* _rewardId_, *luaindex* _variation_, *luaindex* _action_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward item. |
| variation | luaindex | The variation index of the reward item. |
| action | luaindex | The index of the action to get the display name for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| actionDisplayName | string | The display name of the action. |

## Example

```lua
local actionName = GetRewardPreviewActionDisplayName(rewardId, variation, action)
