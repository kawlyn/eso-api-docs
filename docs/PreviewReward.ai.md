+++
title = "PreviewReward"
api_version = "101051"
category = "General"
+++

# PreviewReward

Displays a reward item in the item preview system using the specified reward ID and variation.

## Signature

```lua
PreviewReward(*integer* _rewardId_, *luaindex* _variation_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward to preview. |
| variation | luaindex | The variation index of the reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
PreviewReward(rewardId, variation)
