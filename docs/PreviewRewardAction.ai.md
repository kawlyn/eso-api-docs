+++
title = "PreviewRewardAction"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# PreviewRewardAction

Triggers the preview of a reward item based on its ID, variation, and action.

## Signature

```lua
PreviewRewardAction(*integer* _rewardId_, *luaindex* _variation_, *luaindex* _action_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward to preview. |
| variation | luaindex | The variation index of the reward. |
| action | luaindex | The action index of the reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
PreviewRewardAction(rewardId, variationIndex, actionIndex)
