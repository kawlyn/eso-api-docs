+++
title = "GetLFGActivityRewardUINodeInfo"
api_version = "101051"
category = "General"
+++

# GetLFGActivityRewardUINodeInfo

Retrieves display name, icon, and text color information for a specific node within an LFG activity reward UI data structure.

## Signature

```lua
GetLFGActivityRewardUINodeInfo(*integer* _rewardUIDataId_, *luaindex* _nodeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardUIDataId | integer | The unique identifier for the LFG activity reward UI data. |
| nodeIndex | luaindex | The index of the specific node within the reward data. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the reward. |
| icon | textureName | The texture name for the reward icon. |
| textColorRed | number | The red component of the text color. |
| textColorBlue | number | The blue component of the text color. |
| textColorGreen | number | The green component of the text color. |

## Example

```lua
local displayName, icon, textColorRed, textColorBlue, textColorGreen = GetLFGActivityRewardUINodeInfo(rewardUIDataId, nodeIndex)
