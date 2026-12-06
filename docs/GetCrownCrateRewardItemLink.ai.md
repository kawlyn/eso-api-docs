+++
title = "GetCrownCrateRewardItemLink"
api_version = "101051"
category = "General"
+++

# GetCrownCrateRewardItemLink

Retrieves the item link for a specific reward in a Crown Crate.

## Signature

```lua
GetCrownCrateRewardItemLink(luaindex rewardIndex, [LinkStyle|#LinkStyle] linkStyle)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardIndex | luaindex | The index of the reward in the Crown Crate. |
| linkStyle | [LinkStyle|#LinkStyle] | The style of the link to return. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string for the specified reward. |

## Example

```lua
local itemLink = GetCrownCrateRewardItemLink(rewardIndex)
