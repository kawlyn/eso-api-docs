+++
title = "SetCrownCrateReward"
api_version = "101051"
category = "General"
+++

# SetCrownCrateReward

Sets the tooltip content for a Crown Crate reward item.

## Signature

```lua
SetCrownCrateReward(luaindex rewardIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardIndex | luaindex | The index of the reward item to display in the tooltip. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ItemTooltip:SetCrownCrateReward(rewardIndex)
